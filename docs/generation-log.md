# Generation log

## 2026-12-05 — MAM-01 v0.1

- Provider: fal.ai
- Endpoint: `fal-ai/hunyuan-3d/v3.1/pro/image-to-3d`
- Input: original user-approved **concept board** with multiple views.
- Generation: Normal with texture, 500000 target faces, PBR off.
- Result: 35,328,708-byte GLB + OBJ + PNG texture + PNG thumbnail.
- Reference manifest: [models/MAM-01-v0.1/manifest.json](../models/MAM-01-v0.1/manifest.json)
- Quality status: UNREVIEWED, NOT PRINT-READY.
- Missing checks: real Mắm photo identity comparison, orientation, mesh manifold, dimensional sizing, red scarf geometry, integral loop, multi-material split, slicer test, physical prototype.
- Risk: source poster is not an isolated object photograph; likely image-to-3D ambiguity.

Do not label 5 versions complete. Only one exploratory MAM-01 mesh was generated.

## 2026-12-05 — Visual QA update

**REJECTED MAM-01 v0.1.** Opened the actual fal thumbnail at 512×512. It depicts several full dogs, floating dog parts and multiple ring shapes, not one isolated sitting dog. Therefore do not promote this GLB to the 3D Studio, Bambu Studio or STL exports. The model itself has not been downloaded to local workspace, so manifoldness/face count/thickness remain unchecked. The earlier label "unreviewed" is superseded by this visual rejection.

**Corrective next input**: the actual owner-supplied single sitting photograph (2026-12-04 Screenshot at 22.20.45.png) has been cropped privately to one dog (694×1009 JPEG). It is not committed because repository is public. A studio single-subject image could improve generation further, but should be grounded in owner photos, not a multi-object concept board.

**Blocker:** fal connected account Duc Vo returned `balance_exhausted` on upload. Further uploads and generations are halted until credits are added. No automatic retry is authorized. Use the same generation endpoint after credit restoration, and continue separately with mesh QA and Blender adjustments.
