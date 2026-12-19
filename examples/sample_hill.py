#! python 3
"""Generate four nested hill contours and two rejection cases in a blank model."""
import rhinoscriptsyntax as rs


def main():
    ids = []
    for z in range(1, 5):
        x, y = 20 - 3*z, 15 - 2*z
        pts = [(-x, -y, z), (x-3, -y, z), (x, -y+3, z),
               (x, y, z), (-x+4, y, z), (-x, y-4, z)]
        ids.append(rs.AddPolyline(pts + pts[:1]))
    ids.append(rs.AddLine((21, 0, 1), (25, 0, 1)))
    ids.append(rs.AddPolyline([(21, 3, 1), (25, 3, 2), (25, 6, 2), (21, 3, 1)]))
    rs.UnselectAllObjects()
    rs.SelectObjects(ids)
    rs.ZoomExtents()
    print("Run stepped_terrain.py with thickness 1. Expect four slabs and two skips.")


if __name__ == "__main__":
    main()
