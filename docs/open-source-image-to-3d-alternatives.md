# Alternative routes when fal has no credit (2026-12-05)

## Key principle
fal is an optional hosted image-to-3D accelerator. The *required* gate is a correct, verified physical **3D mesh**, not a particular provider. Continue docs, owner-photo reference cleanup, mesh QA, Three.js viewer, Blender work and Bambu print profiles with fal inactive. **Do not** skip geometry itself: a concept image cannot become printable 3MF without modeling.

## Shortlist (verify upstream licenses and weights before commercialization)

| Tool | Main repo | Hardware/notes | Fit for MẮM |
|---|---|---|---|
| TripoSR | https://github.com/VAST-AI-Research/TripoSR | MIT; ~6GB VRAM documented default | Lightweight first baseline; requires cleanup/fur sculpt |
| Stable Fast 3D | https://github.com/Stability-AI/stable-fast-3d | ~6GB VRAM default; Stability AI Community License, commercial thresholds/registration | Quick textured GLB; better than collage; Blender cleanup |
| InstantMesh | https://github.com/TencentARC/InstantMesh | Apache-2.0 repo; CUDA and dependencies | Baseline alternate; check model asset terms |
| Hunyuan3D-2 | https://github.com/Tencent-Hunyuan/Hunyuan3D-2 | ~6 GB shape, ~16 GB shape+texture per repo readme; licensing needs review | More advanced alternative, depends on GPU |
| Hunyuan3D-2.1 | https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1 | ~10 GB shape, 21 GB texture, 29 GB combined | Higher resource requirements |
| TRELLIS.2 | https://github.com/microsoft/TRELLIS.2 | Linux NVIDIA >=24GB per readme, MIT assets | Higher-fidelity experimentation if renting GPU |
| Blender manual sculpt | https://www.blender.org | GPU generation not needed, skilled manual labor | Best control over anatomy, fur and print geometry |

## Decision for MAM-01
1. **Stop using V0.1**: collage produced multiple dogs/loose parts.
2. Start with private cropped image of actual sitting Mắm; create a single isolated subject (not a contact sheet).
3. Try TripoSR or Stable Fast 3D first if available compute meets documented prerequisites; do not claim our environment supports it without an execution test.
4. Clean and sculpt in Blender: one recognizable Border Collie, printable sculpted fur clumps, red scarf as geometry, one strong ring, watertight components and material separation.
5. Test actual GLB viewer and mesh geometry, then slice with Bambu Studio. Check 50mm and 80mm prototypes.
6. If local GPU is insufficient, optionally use a rented NVIDIA GPU, or skip AI and manually sculpt in Blender.

## Practical computer constraints
- A Radeon RX 6600 XT 8GB has VRAM in range for some 6GB models, **but** official CUDA-first projects may not run as-is on AMD Windows/Linux. Hardware and software compatibility must be tested; VRAM alone is not a guarantee.
- A MacBook M1 Pro with 16GB unified memory is not a CUDA GPU; consider Blender sculpt and CPU/MPS-supported workloads rather than claiming seamless local inference.
- Open-source weights are not the same as free compute. Renting GPU has a cost; manually sculpting costs time.
- Some model licenses may impose commercial restrictions even when code is available. Confirm before selling printables.

## Sources
- https://github.com/VAST-AI-Research/TripoSR
- https://github.com/Stability-AI/stable-fast-3d
- https://github.com/TencentARC/InstantMesh
- https://github.com/Tencent-Hunyuan/Hunyuan3D-2
- https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1
- https://github.com/microsoft/TRELLIS.2

**Status:** research documented; no open-source inference was executed; no new Mắm V0.2 printable mesh exists yet.
