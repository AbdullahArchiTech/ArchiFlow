#! python 3
"""Create separately editable terrain slabs from horizontal hill contours."""
import Rhino.Geometry as rg
import rhinoscriptsyntax as rs
import scriptcontext as sc
from System import Guid


def add_slab(curve_id, depth, tol):
    curve = rs.coercecurve(curve_id)
    if not curve or not curve.IsValid or not curve.IsClosed:
        return "invalid or open"
    box = curve.GetBoundingBox(True)
    if box.Max.Z - box.Min.Z > tol or not curve.IsPlanar(tol):
        return "not horizontal"
    hits = rg.Intersect.Intersection.CurveSelf(curve, tol)
    if hits is not None and hits.Count:
        return "self-intersecting"
    wall = rg.Surface.CreateExtrusion(curve, rg.Vector3d(0, 0, -depth))
    solid = wall.ToBrep().CapPlanarHoles(tol) if wall else None
    if not solid or not solid.IsValid or not solid.IsSolid:
        return "could not cap"
    if solid.SolidOrientation == rg.BrepSolidOrientation.Inward:
        solid.Flip()
    name = "ArchiFlow_Z_{:.6f}".format(box.Min.Z)
    if not rs.IsLayer(name):
        rs.AddLayer(name)
    layer = sc.doc.Layers.FindByFullPath(name, -1)
    if layer < 0 or sc.doc.Layers[layer].IsLocked or not sc.doc.Layers[layer].IsVisible:
        return "output layer unavailable"
    attr = sc.doc.CreateDefaultAttributes()
    attr.LayerIndex = layer
    attr.Name = "Terrain slab Z={:.6f}".format(box.Min.Z)
    if sc.doc.Objects.AddBrep(solid, attr) == Guid.Empty:
        return "could not add solid"
    return None


def main():
    ids = rs.GetObjects("Select closed hill contours", rs.filter.curve, preselect=True)
    if not ids:
        return
    tol = sc.doc.ModelAbsoluteTolerance
    depth = rs.GetReal("Thickness in model units", max(1.0, 2 * tol), 2 * tol)
    if depth is None:
        return
    made = 0
    for i, cid in enumerate(ids, 1):
        try:
            reason = add_slab(cid, depth, tol)
        except Exception as exc:
            reason = str(exc) or type(exc).__name__
        if reason:
            print("Skipped curve {} ({}) - {}".format(i, cid, reason))
        else:
            made += 1
    sc.doc.Views.Redraw()
    print("Created {} slabs from {} curves.".format(made, len(ids)))


if __name__ == "__main__":
    main()
