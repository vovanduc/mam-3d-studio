# Source mesh audit

Inspected owner-supplied Dog.3mf and Dog_stls.zip locally. STL entry obj_1_quant_1.stl: 25,031,584 bytes; 500,630 triangles; 250,319 merged vertices; watertight according to trimesh; axis-aligned extents 49.6334 x 28.8591 x 39.9364 mm. Watertightness alone does not certify printability.

3MF project_settings.config: Bambu Lab H2D, two 0.4mm nozzles, 0.2mm layer height, PLA x3, colors #D3B7A7 / #B41513FF / #1D1511FF, 2 wall loops, 15% sparse infill, support enabled. model_settings.config describes main dog mesh (499190 faces), positive cylinder (1440 faces) and negative cylinder (1440 faces). These are stored settings, not verified physical print results.

## Implications for Mắm
Use source as construction/style benchmark. Test 0.4mm baseline and 0.2mm detail profile. Sculpt Border Collie anatomy and coat separately; do not merely recolor Labrador. Preserve recognizable face markings and stable fur relief. Source redistribution license remains unverified; no source binaries committed. No new Mắm mesh created by this audit.
