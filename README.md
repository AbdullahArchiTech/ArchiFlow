# ArchiFlow

Turn closed hill contours into a stepped site model in Rhino 8 or later. Each contour becomes an editable solid on a layer named for its top elevation. The original curves stay in place.

**Status** — Early prototype. The Rhino example below is a manual check. Runtime verification is pending.

## Try a sample hill

1. Download the repository using **Code → Download ZIP** and extract it.
2. In a blank Rhino model with absolute tolerance 0.01, run `ScriptEditor`. Open [sample_hill.py](examples/sample_hill.py) and run it with Python 3. It draws and selects six curves near the origin.
3. Open [stepped_terrain.py](stepped_terrain.py) and run it. If prompted, select all six curves. Enter **1** for thickness.
4. Switch to Shaded perspective. Check the command history for four solids and two skipped curves. The open line and tilted triangle should remain as curves.
5. Use `SelClosedPolysrf` to check the solids. Hide each output layer in turn to inspect the steps.

| Layer | Bottom Z | Top Z |
| --- | ---: | ---: |
| ArchiFlow_Z_1.000000 | 0 | 1 |
| ArchiFlow_Z_2.000000 | 1 | 2 |
| ArchiFlow_Z_3.000000 | 2 | 3 |
| ArchiFlow_Z_4.000000 | 3 | 4 |

## Use your own contours

Work on a copy. Select simple, closed, horizontal outlines at their actual world Z elevations. For a hill, smaller outlines should sit above larger ones. Run the terrain script and enter the contour interval in document units. For example, use 2 for two-foot contours in a feet model, or 24 in an inches model.

Each slab extends **downward** from its contour. A single thickness applies to the entire selection. Uneven elevation intervals can leave gaps or overlaps. For variable intervals, process one level at a time. Rerunning on the same curves adds duplicate solids.

The script does not assign heights to flat drawings, close site boundaries, subtract holes, interpret depressions or merge overlapping outlines. It skips open, tilted and self-intersecting curves. Check the command history if a contour fails.

## Feedback

Please include your Rhino version, document units, tolerance, thickness and the smallest reproducible example in an issue. Remove confidential site details before sharing geometry.

[MIT license](LICENSE)
