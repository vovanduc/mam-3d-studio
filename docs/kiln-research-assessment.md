# Kiln (Qiao et al., 2026) — fit assessment for MẮM 3D Studio

Reviewed on 2026-12-05.

## Identify the correct Kiln

The requested project is **Kiln: Asynchronous Flow for Artist Mesh Generation, Editing, and Refinement**, by Kaichun Qiao and collaborators, NOT the unrelated open-source MCP/printer management projects also called Kiln.

- Project: https://dolphinqiao.github.io/kiln/#gallery
- Paper: https://arxiv.org/abs/2611.37349 (submitted November 27, 2026)
- Hugging Face paper discussion: https://huggingface.co/papers/2611.37349

## What the paper actually describes

Kiln is an **existing-surface-conditioned** mesh generation/retopology/refinement method. It is **not** a direct single-photo-to-printable-dog pipeline.

1. A spatially addressable mesh VAE assigns latent codes to 3D anchors.
2. An asynchronous flow-matching model controls which regions of mesh latents are regenerated while holding others fixed.
3. It produces artist-oriented **triangle or quad meshes** with a soft target vertex budget up to **20K vertices**.
4. Local shape editing changes one region; local topology refinement can repair/reconnect a patch without changing the intended whole form.
5. The team's gallery shows triangle/quad output, vertex count control and localized modification examples. Research benchmarks report improved topology quality, but **that does not certify a model's physical 3D printability**.

## Project relevance

| Stage | Kiln potential | Readiness |
| --- | --- | --- |
| Photo → first Mắm mesh | Not Kiln's primary role; use TripoSR / Stable Fast 3D / Hunyuan3D / sculpt | No |
| Repair dense AI mesh topology | Strong research fit | Research-only |
| Lower polygon count for 3D web viewer | Strong research fit, but may alter silhouette/fur | Research-only |
| Local edits to ears, scarf, ring | Promising method if implementation becomes available | Research-only |
| Generate accurate fine fur | Not demonstrated for reliable printable individual hairs | Unverified |
| Export STL/3MF with Bambu colors | Not demonstrated as turnkey export | No |
| Physical strength/wall/slicer validation | Outside paper scope | No |

## Availability and constraints

As of this research date, the project's public page and paper do not provide a runnable public implementation or pretrained weights. A third-party analysis dated December 2, 2026 separately notes no released code or weights. Therefore **not currently installable as an open-source replacement for fal**. Do not confuse it with github.com/instruktlabs/kiln or github.com/codeofaxel/Kiln, which are different projects. Inference GPU and licensing terms are unverified; high training hardware in the paper is not an inference requirement.

## Proposed integration if code is later released

```
Private owner photo
  -> single-subject Image-to-3D (or Blender sculpt)
  -> source high-detail mesh
  -> optional Kiln mesh refinement/retopology
  -> Blender reconstruct/preserve fur relief, UV/materials and keyring
  -> QA: components, manifold, thickness, object scale
  -> approved GLB for Three.js review
  -> Bambu Studio / OrcaSlicer -> approved multicolor 3MF/STL
  -> physical print tests
```

**Do not delete original detailed source mesh:** Kiln retopology may change UVs, textures/material bindings or small fur features; keep side-by-side versions and compare silhouette and visual fidelity before export.

## Decision

**WATCHLIST / NOT BLOCKING**. Continue with open-source available generators + Blender. Re-evaluate Kiln only after verified code and weights are released and legal terms are known. Optional update to research tracker, not a production dependency.

## Sources

- https://dolphinqiao.github.io/kiln/
- https://arxiv.org/abs/2611.37349
- https://huggingface.co/papers/2611.37349
- https://piazr.github.io/applied-ai/applied-ai-pov-2026-12-02-3d-445255
