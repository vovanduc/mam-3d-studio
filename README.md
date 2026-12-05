# MẮM 3D STUDIO

**Personalized Border Collie 3D keychain and collectible series, from reference images to print-ready models.**

> Status (2026-12-05): Design concept approved. One exploratory AI GLB was generated and **rejected** (multiple dogs in a collage). **No accepted Mắm mesh** and no print-validated STL/3MF exist. The website scaffold is untested.

## Project goals
- Recreate **Mắm**, a black-and-white Border Collie, faithfully from owner-supplied photographs.
- Use [MakerWorld Labrador Dog Keychain – Cute Puppy Multicolor](https://makerworld.com/en/models/2762284-labrador-dog-keychain-cute-puppy-multicolor?from=search#profileId-3765116) as the principal *stylistic and construction reference*, not as a generic chibi inspiration.
- Make five coordinated poses: Sitting, Standing, Lying, Football, Sleeping.
- Design a tactile, detailed **sculpted-fur** surface that can actually be printed on compatible Bambu Lab machines.
- Build a **real-mesh** 360° review studio with options for pose, accessory, name, size and color; export for production after validation.
- Preserve a reusable workflow for future pet and custom 3D projects.

## Approved design direction
- Realistic miniature / premium collectible look — **not chibi**.
- Black and white fur; recognizable facial stripe, dark eye patches, partly folded ears, fluffy white chest and tail, brown eyes, black nose, cheerful expression.
- Red scarf/bandana is the default option; integrated keychain loop; personalized label **MẮM**.
- Reference height: **50 mm keychain**; also assess **80 mm collectible** to test fur detail.
- Favor geometry shared across five versions for visual consistency.

## Editions
| SKU | Edition | Pose |
| --- | --- | --- |
| MAM-01 | Sitting | Sitting facing forward, red scarf |
| MAM-02 | Standing | Standing, fluffy tail |
| MAM-03 | Lying | Lying with head raised |
| MAM-04 | Football | Posing with soccer ball |
| MAM-05 | Sleeping | Resting/asleep |

## Where to start
- [Full brief](docs/project-brief.md)
- [Decisions and discussion record](docs/decisions.md)
- [Master sculpt specification](docs/modeling-spec.md)
- [Bambu Lab print study](docs/bambu-printing.md)
- [Interactive reviewer specification](docs/review-studio.md)
- [Reference sources and asset handling](references/README.md)
- [Roadmap and deliverable gates](ROADMAP.md)
- [Reusable project workflow](docs/reusable-workflow.md)
- [Forma (Rust/MCP/3D printing addon) assessment](docs/forma-research-assessment.md)
- [Optional Forma CAD/DFM experiment](experiments/forma/README.md)
- [Kiln mesh research assessment](docs/kiln-research-assessment.md)
- [Open-source Image-to-3D alternatives](docs/open-source-image-to-3d-alternatives.md)

## Delivery status and safety
Concept visuals are **rendered ideas**, not proof of printability. Any new 3D model must pass topology, thickness, support, slicer and physical print tests. Source MakerWorld files may have a license; do not redistribute or commercially reuse them without checking permissions.

**Repository visibility notice:** The repository was detected as **public** on 2026-12-04. Do not commit personal pet photos, source model ZIP/3MF, or original assets until privacy and source licenses are deliberately reviewed.

## Proposed implementation
Blender + Python (master sculpt and repeatable conversion), glTF/GLB + Three.js (viewer), React/TypeScript (configurator), Bambu Studio (print preparation), GitHub (documentation/versioning). Treat these as implementation proposals, not completed software.

## Original reference
[MakerWorld model 2762284 — Labrador Dog Keychain Cute Puppy Multicolor](https://makerworld.com/en/models/2762284-labrador-dog-keychain-cute-puppy-multicolor?from=search#profileId-3765116)
