"""yellow_crate.stl -> yellow_crate.usd with physics, following IsaacSim_setting_guide.pptx slides 6-17 for Isaac Sim 6.2.

Guide step (GUI)                          -> here
  File > Import the STL                     read the STL; it is in mm, so points are scaled by 0.001 to meters.
                                            (The GUI import adds Scale:unitsResolve 0.01 and Rotate:unitsResolve
                                            X 90 for cm / Y-up files; this STL is mm and already Z-up.)
  top-level Xform holding the mesh          /yellow_crate (defaultPrim), mesh at /yellow_crate/mesh
  Rigid Body on the top-level Xform         UsdPhysics.RigidBodyAPI
  Collider preset on the mesh               convexDecomposition: an open crate as one convex hull would be a
                                            solid block and nothing could go inside it
  DefaultMaterial > Albedo base color       UsdPreviewSurface, yellow
  Mass on the top-level Xform               UsdPhysics.MassAPI, --mass-kg
  Save As / Script Editor Flatten().Export  stage.GetRootLayer().Export(...)

Run with Isaac Sim's python.sh:  python.sh make_crate_usd.py [--mass-kg 0.5]
"""

import argparse
from pathlib import Path

import numpy as np
import trimesh
from pxr import Gf, Sdf, Usd, UsdGeom, UsdPhysics, UsdShade, Vt

ASSETS = Path(__file__).resolve().parent.parent
MM_TO_M = 0.001
YELLOW = (0.95, 0.75, 0.05)

parser = argparse.ArgumentParser()
parser.add_argument("--stl", default=str(ASSETS / "yellow_crate.stl"))
parser.add_argument("--out", default=str(ASSETS / "yellow_crate.usd"))
# shortcut: the STL is not closed, so its volume (and mass from a density) cannot be computed; weigh the real crate
parser.add_argument("--mass-kg", type=float, default=0.5)
args = parser.parse_args()

mesh = trimesh.load(args.stl, force="mesh")
points = np.asarray(mesh.vertices) * MM_TO_M
size = points.max(axis=0) - points.min(axis=0)
assert np.allclose(size, [0.38, 0.24, 0.105], atol=1e-6), f"unexpected crate size {size} m: check the STL units"

stage = Usd.Stage.CreateInMemory()
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
UsdGeom.SetStageMetersPerUnit(stage, 1.0)
UsdPhysics.SetStageKilogramsPerUnit(stage, 1.0)

root = UsdGeom.Xform.Define(stage, "/yellow_crate")
stage.SetDefaultPrim(root.GetPrim())
UsdPhysics.RigidBodyAPI.Apply(root.GetPrim())
UsdPhysics.MassAPI.Apply(root.GetPrim()).CreateMassAttr(args.mass_kg)

geom = UsdGeom.Mesh.Define(stage, "/yellow_crate/mesh")
geom.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(points.astype(np.float32)))
geom.CreateFaceVertexCountsAttr(Vt.IntArray([3] * len(mesh.faces)))
geom.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(mesh.faces.reshape(-1).astype(np.int32)))
geom.CreateExtentAttr([Gf.Vec3f(*points.min(axis=0)), Gf.Vec3f(*points.max(axis=0))])
geom.CreateSubdivisionSchemeAttr(UsdGeom.Tokens.none)
UsdPhysics.CollisionAPI.Apply(geom.GetPrim())
UsdPhysics.MeshCollisionAPI.Apply(geom.GetPrim()).CreateApproximationAttr(UsdPhysics.Tokens.convexDecomposition)

material = UsdShade.Material.Define(stage, "/yellow_crate/Looks/Yellow")
shader = UsdShade.Shader.Define(stage, "/yellow_crate/Looks/Yellow/Shader")
shader.CreateIdAttr("UsdPreviewSurface")
shader.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(*YELLOW))
shader.CreateInput("roughness", Sdf.ValueTypeNames.Float).Set(0.6)
material.CreateSurfaceOutput().ConnectToSource(shader.ConnectableAPI(), "surface")
UsdShade.MaterialBindingAPI.Apply(geom.GetPrim()).Bind(material)
geom.CreateDisplayColorAttr([Gf.Vec3f(*YELLOW)])

stage.GetRootLayer().Export(args.out)
print(f"wrote {args.out}: {len(mesh.faces)} triangles, size {size.round(4).tolist()} m, mass {args.mass_kg} kg")
