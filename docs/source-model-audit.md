# Source-model audit — 2026-12-04

## Inspected inputs
- `Dog_stls.zip` contains **one STL**: `obj_1_quant_1.stl` (25,031,584 bytes uncompressed).
- `Dog.3mf` is a Bambu Studio project, not merely an ordinary color-textured GLB or a set of independently colored STL parts.
- This audit summarizes actual files supplied by the owner; the source binaries are intentionally not redistributed in this public repository.

## Measured STL mesh
Python `trimesh` inspected the STL extracted from the ZIP.

| Measurement | Result |
|---|---:|
| Triangles | 500,630 |
| Vertices after STL merging | 250,319 |
| Overall bounding box (mm) | 49.633 × 28.859 × 39.936 |
| Watertight connected components | 2 |
| Main dog component triangles | 499,190 |
| Main dog bounding box (mm) | 49.633 × 28.859 × 37.942 |
| Separate ring/cylinder component triangles | 1,440 |
| Small component bounding box (mm) | 6.00 × 3.01 × 6.00 |
| Overall triangulated enclosed volume (mm³) | ≈ 8,861 |

Coordinates in STL are positioned away from origin; translate/center before viewing, **do not assume STL units without 3MF confirmation**. The source 3MF identifies millimeters.

## 3MF findings
The inspected `3D/3dmodel.model` and `Metadata/model_settings.config` include:
- Title: **Labrador Dog Keychain | Cute Puppy Multicolor**
- Designer: **Soluciones_3D**
- License metadata: **MakerWorld Exclusive License**
- Bambu Studio: `02.09.01.70`
- Profile title: `0.2mm layer, 2 walls, 15% infill`
- Plate data nozzle: **0.4 mm**, layer height **0.2 mm**
- Main mesh part: 499,190 faces
- Cylinder positive part: 1,440 faces
- Negative cylinder part in 3MF: 1,440 faces (used in print-project operations)
- 3MF references additional project data and painted/per-face manufacturing configuration; use Bambu Studio for authoritative interpretation.

**Important:** A positive STL plus a project negative part can yield a different production result. STL triangle watertightness alone does not prove final printable ring strength.

## Consequences for Mắm
1. MakerWorld geometry is a **specific design and technical reference**, not an automatically reusable commercial/redistributable mesh.
2. A new independently sculpted Mắm character is preferable without explicit derivative permission.
3. MAM-01 target height 50mm is about 25% larger than the original source height (39.94mm), but scaling blindly is not the chosen artistic workflow.
4. Sculpted black/white Border Collie markings and fluffy coat need actual geometry + color-material separation; source Labrador geometry is not an adequate substitute.
5. Verify intended final dimensions in exported geometry and Bambu Studio, including ring and support.

## Known unknowns
- No assessment of whether MakerWorld license grants adaptation/reuse rights for this particular intended use.
- Original source model is not a Mắm mesh, and no valid Mắm STL/3MF exists at this milestone.
- A file's print-profile metadata is not evidence that the model was successfully tested on a named printer.
