"""Physics check of the converted assets. Run with Isaac Sim's python.sh; exit 0 only if every check passes.

  crate   : falls onto the floor and rests flat; a 5 cm box dropped into it reaches the inside floor, which only
            happens if the collider follows the open shape (convex decomposition), not one solid hull.
  gripper : lite6_gripper.usd loads as one articulation with 6 revolute + 2 prismatic joints and follows joint targets.
"""

import math
import sys
from pathlib import Path

from isaacsim import SimulationApp

app = SimulationApp({"headless": True})

import isaacsim.core.experimental.utils.app as app_utils  # noqa: E402
import isaacsim.core.experimental.utils.stage as stage_utils  # noqa: E402
import numpy as np  # noqa: E402
import omni.usd  # noqa: E402
from isaacsim.core.experimental.prims import Articulation, RigidPrim  # noqa: E402
from isaacsim.core.simulation_manager import SimulationManager  # noqa: E402
from pxr import Gf, Usd, UsdGeom, UsdPhysics  # noqa: E402

ASSETS = Path(__file__).resolve().parent.parent
results = []


def check(name, ok, detail):
    results.append(ok)
    print(f"[VERIFY] {'PASS' if ok else 'FAIL'} {name}: {detail}", flush=True)


def step(seconds, hz=60):
    for _ in range(int(seconds * hz)):
        app.update()


stage_utils.create_new_stage()
stage_utils.set_stage_units(meters_per_unit=1.0)
stage = omni.usd.get_context().get_stage()
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
UsdPhysics.Scene.Define(stage, "/World/physicsScene")
floor = UsdGeom.Cube.Define(stage, "/World/floor")
floor.CreateSizeAttr(1.0)
floor.AddTranslateOp().Set(Gf.Vec3d(0, 0, -0.05))
floor.AddScaleOp().Set(Gf.Vec3f(3, 3, 0.1))
UsdPhysics.CollisionAPI.Apply(floor.GetPrim())

crate = stage.DefinePrim("/World/crate", "Xform")
crate.GetReferences().AddReference(str(ASSETS / "yellow_crate.usd"))
UsdGeom.Xformable(crate).AddTranslateOp().Set(Gf.Vec3d(0, 0, 0.10))
box = UsdGeom.Cube.Define(stage, "/World/box")
box.CreateSizeAttr(0.05)
box.AddTranslateOp().Set(Gf.Vec3d(0, 0, 0.40))
UsdPhysics.RigidBodyAPI.Apply(box.GetPrim())
UsdPhysics.CollisionAPI.Apply(box.GetPrim())
UsdPhysics.MassAPI.Apply(box.GetPrim()).CreateMassAttr(0.05)

robot = stage.DefinePrim("/World/gripper_robot", "Xform")
robot.GetReferences().AddReference(str(ASSETS / "lite6_gripper.usd"))
UsdGeom.Xformable(robot).AddTranslateOp().Set(Gf.Vec3d(1.0, 0, 0))
app.update()

crate_mass = UsdPhysics.MassAPI(crate).GetMassAttr().Get()
check("crate mass attribute", crate_mass == 0.5, f"{crate_mass} kg")
bbox = UsdGeom.BBoxCache(Usd.TimeCode.Default(), ["default"]).ComputeWorldBound(crate).ComputeAlignedRange().GetSize()
check("crate size", np.allclose(bbox, [0.38, 0.24, 0.105], atol=1e-3), f"{[round(v, 4) for v in bbox]} m")

roots = Articulation.fetch_articulation_root_api_prim_paths("/World/gripper_robot")
check("gripper articulation root", roots and roots[0] is not None, str(roots))
joints = [p for p in Usd.PrimRange(robot) if p.IsA(UsdPhysics.Joint)]
revolute = sorted(p.GetName() for p in joints if p.IsA(UsdPhysics.RevoluteJoint))
prismatic = sorted(p.GetName() for p in joints if p.IsA(UsdPhysics.PrismaticJoint))
check("gripper joints", len(revolute) == 6 and len(prismatic) == 2, f"revolute {revolute}, prismatic {prismatic}")

SimulationManager.setup_simulation(dt=1.0 / 60.0, device="cpu")
app_utils.play()
step(3.0)

crate_pos, crate_quat = (a.numpy() for a in RigidPrim("/World/crate").get_world_poses())
box_pos, _ = (a.numpy() for a in RigidPrim("/World/box").get_world_poses())
tilt = 2 * math.degrees(math.acos(min(1.0, abs(float(crate_quat[0][0])))))
check("crate rests on the floor", abs(crate_pos[0][2]) < 0.005 and tilt < 1.0, f"z {crate_pos[0][2]:.4f} m, tilt {tilt:.2f} deg")
inside = box_pos[0][2] < 0.10 and abs(box_pos[0][0]) < 0.17 and abs(box_pos[0][1]) < 0.10
check("box lands inside the crate", inside, f"box at {box_pos[0].round(4).tolist()} m (crate rim at z 0.105)")

# lite6_map.py, which uses this robot, rewrites every drive to 20000/1000; the converter default (100/1) lets gravity
# sag joint2/joint3 by ~0.05 rad, so test with the gains the robot actually runs with.
for prim in joints:
    kind = "angular" if prim.IsA(UsdPhysics.RevoluteJoint) else "linear"
    drive = UsdPhysics.DriveAPI.Apply(prim, kind)
    drive.GetStiffnessAttr().Set(20000.0)
    drive.GetDampingAttr().Set(1000.0)
art = Articulation(roots[0])
names = list(art.dof_names)
target = np.zeros((1, len(names)))
wanted = {"joint1": 0.5, "joint2": -0.3, "joint3": 0.8, "joint5": 0.4}
for name, value in wanted.items():
    target[0, names.index(name)] = value
art.set_dof_position_targets(target)
step(3.0)
reached = art.get_dof_positions().numpy()[0]
errors = {n: abs(reached[names.index(n)] - v) for n, v in wanted.items()}
check("gripper follows joint targets", max(errors.values()) < 0.05, {n: round(e, 4) for n, e in errors.items()})

app_utils.stop()
print(f"[VERIFY] {'ALL PASS' if all(results) else 'FAILED'} ({sum(results)}/{len(results)})", flush=True)
app.close()
sys.exit(0 if all(results) else 1)
