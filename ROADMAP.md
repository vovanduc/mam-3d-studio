# MẮM 3D Studio — Roadmap

Updated 2026-12-05. Concept art is not printable geometry. Forma evaluated for optional CAD/DFM integration (research + sample script only, **not executed**).

| Stage | Deliverable | Status |
|---|---|---|
| V0.1 | Mắm photos and MakerWorld source reference | Supplied in conversation, binaries not uploaded here |
| V0.2 | Realistic five-pose concept image | Direction approved |
| V0.3 | GitHub docs and review site scaffold | Source/docs committed; website scaffold untested |
| V0.4 | Detailed master Mắm sculpture | No accepted mesh; generated V0.1 was rejected for multiple subjects |
| V0.5 | Five final pose meshes | Not built |
| V0.6 | Interactive viewer displaying real GLB | Scaffold only |
| V0.7 | Color separation and Bambu Studio validation | Not started |
| V0.8 | Physical print tests: 50mm and 80mm | Not started |
| V1.0 | Released, print-validated STL/3MF | Not started |

## Optional tools R&D
- [x] Review Forma v0.4.5 Rust/MCP/WASM and `forma-print` source/docs: [assessment](docs/forma-research-assessment.md)
- [x] Add a standalone loop-geometry pilot script: [experiments/forma](experiments/forma/)
- [ ] Run Forma engine smoke test in pinned environment, export sample GLB/3MF and inspect in Bambu Studio
- [ ] Run `forma-print` DFM on a genuine single-Mắm mesh only after source mesh passes identity QA
- [ ] Check GPL obligations before embedding or distributing Forma code
- [ ] Revisit Kiln if actual code/weights are released

## Next actions
- [ ] Check MakerWorld source model license and redistribution limits
- [x] Audit source Dog_stls.zip / Dog.3mf and record existing mesh characteristics
- [x] Generate and visually reject first multi-object GLB based on concept collage
- [ ] Re-run MAM-01 using isolated single-photo input after fal credits are restored
- [ ] Sculpt Mắm face with identifying fur and markings
- [ ] Present front, side, back and 45-degree renders of actual mesh
- [ ] Approve MAM-01 before deriving remaining poses
- [ ] Build color/material-separated production geometry
- [ ] Test structural integrity of keychain loop and fur
- [ ] Inspect slicer previews; test-print 50mm and 80mm
