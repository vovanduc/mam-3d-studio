# MẮM 3D Studio review prototype

This starter viewer is **deliberately honest about missing geometry**. It does not invent a cartoon dog. Place licensed/approved real meshes at `public/models/mam-01.glb` etc.

## Run
```bash
npm install
npm run dev
```
Open URL reported by Vite. UI saves review settings as JSON, but settings are not automatically CAD modifications. Until mesh exists, viewer shows a clear empty state.

## Planned upgrades
Multi-material named mesh parts, orbit camera presets, real variation switching, printable geometry export links, model version checks, visual comparison to owner photos.
