#!/usr/bin/env python3
"""Inspect generated GLB/STL/OBJ for multi-component and printability warnings.

Usage:
    python scripts/validate_mesh.py path/to/model.glb --out reports/model.json

This utility checks geometry; appearance and print-readiness require human,
slicer, and physical inspections. It intentionally never auto-approves a mesh.
"""
import argparse
import json
from pathlib import Path

import trimesh


def inspect(path: Path) -> dict:
    loaded = trimesh.load(str(path), force="scene", process=False)
    meshes = [g.copy() for g in loaded.geometry.values() if isinstance(g, trimesh.Trimesh)]
    result = {
        "source": path.name,
        "mesh_instances_in_scene": len(meshes),
        "watertight": False,
        "print_ready": False,
        "warnings": [],
        "checks": []
    }
    if not meshes:
        result["warnings"].append("No triangle meshes found")
        return result
    merged = trimesh.util.concatenate(meshes)
    components = merged.split(only_watertight=False)
    bounds = merged.bounds.tolist()
    extents = merged.extents.tolist()
    result.update(
        vertex_count=int(len(merged.vertices)),
        face_count=int(len(merged.faces)),
        independent_components=len(components),
        bounds=bounds,
        unscaled_extents=extents,
        watertight=bool(merged.is_watertight),
        winding_consistent=bool(merged.is_winding_consistent),
        volume=float(merged.volume) if merged.is_watertight else None,
        units=str(merged.units or "unverified")
    )
    sizes = sorted((int(len(c.faces)) for c in components), reverse=True)
    result["component_face_counts_top20"] = sizes[:20]
    if len(components) > 5:
        result["warnings"].append(
            "Many disconnected components: check for multi-subject collage, separate pieces or floating artifacts"
        )
    if not merged.is_watertight:
        result["warnings"].append("Mesh is not watertight")
    if not merged.is_winding_consistent:
        result["warnings"].append("Inconsistent winding")
    if any(e <= 0 for e in extents):
        result["warnings"].append("Degenerate bounding box")
    result["warnings"].append("Millimeter size, thin features, loop strength, support geometry and multicolor separability NOT verified")
    result["checks"] = [
        "Open GLB in real 3D viewer; confirm exactly one MAM-01 dog",
        "Compare front/side/back with owner photos",
        "Verify scarf and ring are physically printable",
        "Measure dimensions in mm after explicit scale",
        "Check Bambu Studio sliced preview per layer",
        "Print 50mm and 80mm prototypes and test loop strength"
    ]
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mesh", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if not args.mesh.is_file():
        parser.error("Mesh file missing")
    result = inspect(args.mesh)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
