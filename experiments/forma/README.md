# Forma pilot — standalone attachment geometry (not Mắm model)

The experiment is deliberately limited to simple **parametric attachment engineering**. Forma does **not** generate Mắm from a photo and the files here are NOT ready to print as a keychain.

## Goals

1. Validate Forma engine startup with no NVIDIA GPU.
2. Build a watertight 3D loop as an individual part in **millimeters**.
3. Inspect invariant/units/preview, export 3MF and GLB.
4. Build and run `forma-print` for Bambu DFM without changing original sculpt.
5. Reject result if loop is physically disconnected, lacks strength, or changes the approved fur sculpt.

## Script

See [ring-prototype.forma](ring-prototype.forma), a 3D torus **reference fixture only**; its location relative to a Mắm head remains unresolved. Do not call it a finished loop on the dog.

## Proposed dry run (unexecuted)

```bash
# From cloned wrong-nebula/forma repository or installed forma-3d
npx -y forma-3d eval --strict --unit mm \
  --out ring-prototype.3mf \
  --render ring-prototype.png \
  experiments/forma/ring-prototype.forma

# For the native addon, first build separately in Forma's own workspace:
cargo build --release -p forma-print
./target/release/forma-print profiles --tech fdm --json
./target/release/forma-print check ring-prototype.3mf \
  --printer bambu_a1 --unit auto --nozzle 0.4 --json
```

**NOTE:** The example paths assume a workspace where the script is accessible; executing inside `mam-3d-studio` with npx is simpler. The `cargo build` command runs in **Forma's cloned source directory**, not this repository. Check all behavior against pinned source version and do not assume the addon is available through the npm package.

## Acceptance
- Mesh closed and oriented as expected; validate reported physical dimensions.
- Check 3MF open and dimensions in Bambu Studio.
- Later attach to one approved Mắm mesh using controlled booleans and verify junction wall thickness.
- Printed loop break tests must be separate.

## Rights and release
Forma source GPL-3.0-or-later. This repository links to it; does not vendor its source or WASM and does not embed the library into the website. Revisit copyleft implications before any redistributed/proprietary packaged product.
