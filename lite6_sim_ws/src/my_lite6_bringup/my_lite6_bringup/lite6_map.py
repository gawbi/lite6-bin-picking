"""Lite6 (그리퍼만, 손목카메라 없음) Isaac Sim bringup — lite6_project/assets/lite6.usd

xarm fake 컨트롤러의 /joint_states 를 받아서 Isaac 로봇이 그대로 따라 움직인다.
(stage/Articulation 구성은 ~/project/Simulation/isaacsim/robot_sim.py 방식 —
 Isaac Lab 3 InteractiveScene 경로는 이 환경에서 physics view가 깨져서 안 씀)

  1) ros2 launch xarm_moveit_config lite6_moveit_fake.launch.py add_gripper:=true   # lite6_project/xarm_ros2
  2) lab lite6_map.py                                 # conda activate sim 상태에서
  3) ros2 run my_lite6_control moveit2_action         # /target_pose -> IK/plan -> follow_joint_trajectory
  4) ros2 run my_lite6_control ee_6d                  # x y z [roll pitch yaw] 입력

Isaac은 /joint_states 를 퍼블리시하지 않음 (fake 컨트롤러와 충돌 방지).
finger_joint2 는 URDF에서 finger_joint1 의 mimic 이라 같은 값으로 넣어줌.
"""
import argparse
import os
from contextlib import ExitStack

from isaaclab.app import add_launcher_args, launch_simulation  # Isaac Lab 3.0.0: AppLauncher is deprecated

# lite6_project/lite6_sim_ws/src/my_lite6_bringup/my_lite6_bringup/lite6_map.py -> lite6_project/
PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
DEFAULT_USD = os.path.join(PROJECT_DIR, "assets", "lite6.usd")

parser = argparse.ArgumentParser()
parser.add_argument("--usd", default=DEFAULT_USD)
parser.add_argument("--topic", default="/joint_states")
# Isaac Lab 3.0.0 dropped --headless: a run with no --visualizer is headless. Kept here so old commands still work.
parser.add_argument("--headless", action="store_true", help="run without the Kit window")
parser.add_argument("--log-every", type=float, default=5.0,
                    help="print the Isaac robot's link_eef world position every N s, to compare with MoveIt's /tf (0 = off)")
add_launcher_args(parser)
args = parser.parse_args()

# robot_sim.py 와 같은 설정: Isaac Sim base experience + 기본 GUI
# isaaclab.sh exports ISAACLAB_PATH; _isaac_sim links to this PC's Isaac Sim build (x86_64, not linux-aarch64)
ISAACSIM_ROOT = os.environ.get("ISAACSIM_PATH") or os.path.join(os.environ["ISAACLAB_PATH"], "_isaac_sim")
args.experience = args.experience or os.path.join(ISAACSIM_ROOT, "apps", "isaacsim.exp.base.kit")
if not args.headless:
    args.visualizer = args.visualizer or ["kit"]
args.require_kit = True  # this script runs the Kit app loop itself (what AppLauncher used to request)
RUNTIME = ExitStack()
RUNTIME.enter_context(launch_simulation(None, args))

import omni.kit.app  # noqa: E402

simulation_app = omni.kit.app.get_app()

import time

import numpy as np
import omni.timeline
import omni.usd
import rclpy
from isaacsim.core.experimental.prims import Articulation, XformPrim
from pxr import Gf, PhysxSchema, Usd, UsdGeom, UsdLux, UsdPhysics
from rclpy.node import Node
from sensor_msgs.msg import JointState

ROBOT_PATH = "/World/robot"
MIMIC = {"finger_joint1": "finger_joint2"}
STIFFNESS, DAMPING = 20000.0, 1000.0      # robot_sim.py 기본값


def update(n=1):
    for _ in range(n):
        simulation_app.update()


def build_stage():
    ctx = omni.usd.get_context()
    ctx.new_stage()
    update(5)
    stage = ctx.get_stage()
    UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
    UsdGeom.SetStageMetersPerUnit(stage, 1.0)
    UsdPhysics.SetStageKilogramsPerUnit(stage, 1.0)
    stage.SetDefaultPrim(UsdGeom.Xform.Define(stage, "/World").GetPrim())

    scene = UsdPhysics.Scene.Define(stage, "/World/physicsScene")
    scene.CreateGravityDirectionAttr(Gf.Vec3f(0.0, 0.0, -1.0))
    scene.CreateGravityMagnitudeAttr(9.81)
    PhysxSchema.PhysxSceneAPI.Apply(scene.GetPrim())

    floor = UsdGeom.Cube.Define(stage, "/World/floor")
    floor.CreateSizeAttr(1.0)
    floor.AddTranslateOp().Set(Gf.Vec3d(0.0, 0.0, -0.005))
    floor.AddScaleOp().Set(Gf.Vec3f(4.0, 4.0, 0.01))
    floor.CreateDisplayColorAttr([Gf.Vec3f(0.5, 0.5, 0.5)])
    UsdPhysics.CollisionAPI.Apply(floor.GetPrim())

    UsdLux.DomeLight.Define(stage, "/World/dome").CreateIntensityAttr(1000.0)
    sun = UsdLux.DistantLight.Define(stage, "/World/sun")
    sun.CreateIntensityAttr(2000.0)
    sun.AddRotateXYZOp().Set(Gf.Vec3f(-45.0, 0.0, 30.0))

    robot = stage.DefinePrim(ROBOT_PATH, "Xform")
    robot.GetReferences().AddReference(args.usd)
    update(5)

    # joint drive 설정 + self-collision off
    for p in Usd.PrimRange(stage.GetPrimAtPath(ROBOT_PATH)):
        if p.IsA(UsdPhysics.RevoluteJoint):
            kind = "angular"
        elif p.IsA(UsdPhysics.PrismaticJoint):
            kind = "linear"
        else:
            if p.HasAPI(UsdPhysics.ArticulationRootAPI):
                PhysxSchema.PhysxArticulationAPI.Apply(p).CreateEnabledSelfCollisionsAttr().Set(False)
            continue
        drive = UsdPhysics.DriveAPI.Apply(p, kind)
        drive.CreateTypeAttr("force")
        drive.CreateStiffnessAttr(STIFFNESS)
        drive.CreateDampingAttr(DAMPING)
        drive.CreateTargetPositionAttr(0.0)
    return stage


class JointStateFollower(Node):
    def __init__(self, topic):
        super().__init__("lite6_map")
        self.latest = {}
        self.create_subscription(JointState, topic, self._cb, 10)

    def _cb(self, msg: JointState):
        for n, p in zip(msg.name, msg.position):
            self.latest[n] = p
            if n in MIMIC:
                self.latest[MIMIC[n]] = p


def set_viewport_camera(eye=(1.1, 1.1, 0.8), target=(0.0, 0.0, 0.25)):
    """Start looking at the robot (the Kit default camera is far away). Same call as lite6_motion_sim.py."""
    try:
        from omni.kit.viewport.utility import get_active_viewport
        from omni.kit.viewport.utility.camera_state import ViewportCameraState
        viewport = get_active_viewport()
        if viewport is None:  # headless
            return
        state = ViewportCameraState("/OmniverseKit_Persp", viewport)
        state.set_position_world(Gf.Vec3d(*eye), True)
        state.set_target_world(Gf.Vec3d(*target), True)
    except Exception as e:
        print(f"[WARN] viewport camera not set: {e}", flush=True)


def main():
    build_stage()

    root = Articulation.fetch_articulation_root_api_prim_paths(ROBOT_PATH)[0]
    if root is None:
        print(f"[ERROR] no articulation root under {ROBOT_PATH} in {args.usd}", flush=True)
        return
    art = Articulation(root)

    timeline = omni.timeline.get_timeline_interface()
    timeline.play()
    update(2)
    set_viewport_camera()

    names = list(art.dof_names)
    cmd = np.zeros(len(names))

    rclpy.init(args=[])
    node = JointStateFollower(args.topic)

    print("\n==================================================================")
    print(f"[INFO] Lite6 ({args.usd}) Isaac Sim Bring-up Running...")
    print(f"[INFO] articulation: {root}")
    print(f"[INFO] joints: {names}")
    print(f"[INFO] following {args.topic} (xarm lite6_moveit_fake)")
    print("==================================================================\n", flush=True)

    warned = False
    t_log = time.monotonic()
    eef_paths = [str(p.GetPath()) for p in Usd.PrimRange(omni.usd.get_context().get_stage().GetPrimAtPath(ROBOT_PATH))
                 if p.GetName() == "link_eef"]
    eef = XformPrim(eef_paths[0]) if args.log_every and eef_paths else None
    try:
        # rclpy.ok() turns False when Ctrl+C shuts the ROS context down; spinning after that raises RCLError
        while simulation_app.is_running() and rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.0)
            if node.latest:
                for i, n in enumerate(names):
                    if n in node.latest:
                        cmd[i] = node.latest[n]
            elif not warned and timeline.get_current_time() > 3.0:
                print(f"[WARN] {args.topic} 수신 없음 — lite6_moveit_fake 켜져 있는지 확인", flush=True)
                warned = True
            art.set_dof_position_targets(cmd)
            update()
            if eef is not None and node.latest and time.monotonic() - t_log >= args.log_every:
                t_log = time.monotonic()
                try:
                    # world pose of the rendered link; the robot sits at the origin, so this is also link_base frame
                    pos = eef.get_world_poses()[0].numpy().reshape(-1)
                    print(f"[sim] Isaac link_eef at {pos.round(4).tolist()}", flush=True)
                except Exception as e:  # a diagnostic must never stop the robot from following
                    print(f"[WARN] link_eef position log disabled: {e}", flush=True)
                    eef = None
    finally:
        timeline.stop()
        node.destroy_node()
        rclpy.try_shutdown()  # Ctrl+C / SIGTERM already shut the context down; shutdown() would raise


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("lite6_map.py Exit.")
    except Exception:
        import traceback
        traceback.print_exc()   # simulation_app.close()가 프로세스를 바로 끝내서 여기서 찍어둠
    finally:
        RUNTIME.close()  # stops Kit, as AppLauncher's app.close() did
