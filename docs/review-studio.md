# Real-mesh interactive 3D reviewer

Build a review web app that displays **actual sculpted GLB files**. Do not substitute unrelated procedural geometry.

## Controls
- 360-degree orbit, zoom and camera presets
- Choose five edition meshes
- Save review JSON with selected size, scarf/collar, name and pose
- Material/wireframe inspection (when supported by real mesh)
- Explicit maturity: concept, modeled, sliced, physically verified
- Future downloads of approved STL and 3MF only

## Technical proposal
React + TypeScript + Vite + Three.js / React Three Fiber. Real GLB files hosted at `studio/public/models/mam-01.glb` etc. Browser rendering is not a substitute for slicer verification. Preview names and options are not physical geometry unless included in models.

## Definition of done
The viewer uses correct source geometry, loaded and checked; changes visibly correspond to real variants or are labeled review parameters; final export matches production model version.
