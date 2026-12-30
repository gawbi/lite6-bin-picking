"""Screenshots of the converted assets for the research note: the crate with a box dropped inside, and the gripper
robot in a non-zero pose. Run with Isaac Sim's python.sh (opens a window). Captures only the Isaac Sim viewport.

Images go to ~/lite6_project/docs/research_note_images/{crate,gripper}.png
"""

import subprocess
from pathlib import Path

import numpy as np
from isaacsim import SimulationApp

app = SimulationApp({"headless": False, "width": 1280, "height": 720})

import isaacsim.core.experimental.utils.app as app_utils  # noqa: E402
import isaacsim.core.experimental.utils.stage as stage_utils  # noqa: E402
import omni.usd  # noqa: E402
from isaacsim.core.experimental.prims import Articulation  # noqa: E402
from isaacsim.core.rendering_manager import ViewportManager  # noqa: E402
from isaacsim.core.simulation_manager import SimulationManager  # noqa: E402
from pxr import Gf, Usd, UsdGeom, UsdLux, UsdPhysics  # noqa: E402

ASSETS = Path(__file__).resolve().parent.parent
OUT = ASSETS.parent / "docs" / "research_note_images"
OUT.mkdir(parents=True, exist_ok=True)


def capture(name):
    """xwd of the Isaac Sim window only, cropped to the viewport (never the whole screen)."""
    tree = subprocess.run(["xwininfo", "-root", "-tree"], capture_output=True, text=True).stdout
    window = next(line.split()[0] for line in tree.splitlines() if '("IsaacSim"' in line)
    grab = subprocess.run(["xwd", "-id", window, "-silent"], capture_output=True).stdout
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "xwd_pipe", "-i", "-", "-frames:v", "1",
                          "-vf", "crop=950:555:50:30", "-f", "rawvideo", "-pix_fmt", "gray", "-"], input=grab,
                         capture_output=True).stdout
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "xwd_pipe", "-i", "-", "-frames:v", "1",
                    "-vf", "crop=950:555:50:30", str(OUT / f"{name}.png")], input=grab)
    return np.frombuffer(raw, np.uint8).mean() if raw else 0.0


def render_until_lit(name, frames=60, tries=40):
    """The first RTX frames are black; keep rendering until the capture is not."""
    for _ in range(tries):
        for _ in range(frames):
            app.update()
        brightness = capture(name)
        if brightness > 60:
            return brightness
    return brightness


stage_utils.create_new_stage()
stage_utils.set_stage_units(meters_per_unit=1.0)
stage = omni.usd.get_context().get_stage()
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
UsdPhysics.Scene.Define(stage, "/World/physicsScene")
UsdLux.DomeLight.Define(stage, "/World/dome").CreateIntensityAttr(1000.0)
sun = UsdLux.DistantLight.Define(stage, "/World/sun")
sun.CreateIntensityAttr(2500.0)
UsdGeom.Xformable(sun).AddRotateXYZOp().Set(Gf.Vec3f(35.0, 0.0, 40.0))
floor = UsdGeom.Cube.Define(stage, "/World/floor")
floor.CreateSizeAttr(1.0)
floor.AddTranslateOp().Set(Gf.Vec3d(0, 0, -0.05))
floor.AddScaleOp().Set(Gf.Vec3f(4, 4, 0.1))
floor.CreateDisplayColorAttr([Gf.Vec3f(0.55, 0.57, 0.6)])
UsdPhysics.CollisionAPI.Apply(floor.GetPrim())

crate = stage.DefinePrim("/World/crate", "Xform")
crate.GetReferences().AddReference(str(ASSETS / "yellow_crate.usd"))
UsdGeom.Xformable(crate).AddTranslateOp().Set(Gf.Vec3d(0, 0, 0.05))
for i, (x, y) in enumerate([(-0.08, 0.03), (0.0, -0.04), (0.09, 0.02)]):
    box = UsdGeom.Cube.Define(stage, f"/World/box{i}")
    box.CreateSizeAttr(0.05)
    box.AddTranslateOp().Set(Gf.Vec3d(x, y, 0.35 + 0.08 * i))
    box.CreateDisplayColorAttr([Gf.Vec3f(0.2, 0.35, 0.8)])
    UsdPhysics.RigidBodyAPI.Apply(box.GetPrim())
    UsdPhysics.CollisionAPI.Apply(box.GetPrim())
    UsdPhysics.MassAPI.Apply(box.GetPrim()).CreateMassAttr(0.05)

robot = stage.DefinePrim("/World/robot", "Xform")
robot.GetReferences().AddReference(str(ASSETS / "lite6_gripper.usd"))
UsdGeom.Xformable(robot).AddTranslateOp().Set(Gf.Vec3d(0.0, 0.7, 0))
for prim in Usd.PrimRange(robot):  # the gains lite6_map.py runs the robot with (converter default sags)
    if prim.IsA(UsdPhysics.RevoluteJoint) or prim.IsA(UsdPhysics.PrismaticJoint):
        drive = UsdPhysics.DriveAPI.Apply(prim, "angular" if prim.IsA(UsdPhysics.RevoluteJoint) else "linear")
        drive.GetStiffnessAttr().Set(20000.0)
        drive.GetDampingAttr().Set(1000.0)
app.update()

SimulationManager.setup_simulation(dt=1.0 / 60.0, device="cpu")
app_utils.play()
art = Articulation(Articulation.fetch_articulation_root_api_prim_paths("/World/robot")[0])
names = list(art.dof_names)
target = np.zeros((1, len(names)))
for name, value in {"joint1": -0.6, "joint2": 0.2, "joint3": 1.4, "joint5": 1.0, "finger_joint1": 0.0089,
                    "finger_joint2": 0.0089}.items():
    target[0, names.index(name)] = value
art.set_dof_position_targets(target)

ViewportManager.set_camera_view("/OmniverseKit_Persp", eye=np.array([0.55, -0.6, 0.55]), target=np.array([0.0, 0.0, 0.05]))
print("crate brightness", render_until_lit("crate"), flush=True)
ViewportManager.set_camera_view("/OmniverseKit_Persp", eye=np.array([1.05, -0.05, 0.75]), target=np.array([0.0, 0.7, 0.22]))
print("gripper brightness", render_until_lit("gripper"), flush=True)
app_utils.stop()
app.close()
