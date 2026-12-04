#!/usr/bin/env python3
"""Read-only mesh audit. Never uploads any source model or personal photos.

Usage:
  pip install trimesh numpy
  python tools/inspect_reference.py /path/to/Dog_stls.zip
  python tools/inspect_reference.py /path/to/model.stl
Output: local JSON summary for documentation. Works with STL and ZIP containing one STL.
"""
import argparse
import io
import json
import zipfile
from pathlib import Path

import numpy as np
import trimesh


def audit(path: Path) -> dict:
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as archive:
            members = [name for name in archive.namelist() if name.lower().endswith(".stl")]
            if len(members) != 1:
                raise ValueError(f"Expected exactly one STL in archive; found {len(members)}")
            mesh = trimesh.load(io.BytesIO(archive.read(members[0])), file_type="stl")
    elif path.suffix.lower() == ".stl":
        mesh = trimesh.load(str(path), file_type="stl")
    else:
        raise ValueError("Use .stl or a .zip containing exactly one .stl")
    if not isinstance(mesh, trimesh.Trimesh):
        raise ValueError("Expected a single triangular mesh")
    parts = sorted(mesh.split(only_watertight=False), key=lambda m: len(m.faces), reverse=True)
    return {
        "file": path.name,
        "faces": len(mesh.faces),
        "vertices": len(mesh.vertices),
        "watertight": bool(mesh.is_watertight),
        "bounds": np.round(mesh.bounds, 4).tolist(),
        "extents": np.round(mesh.extents, 4).tolist(),
        "volume": round(float(mesh.volume), 4) if mesh.is_watertight else None,
        "parts": [
            {
                "faces": len(part.faces),
                "vertices": len(part.vertices),
                "watertight": bool(part.is_watertight),
                "extents": np.round(part.extents, 4).tolist(),
            }
            for part in parts
        ],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit(args.source)
    serialized = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        args.output.write_text(serialized + "\n", encoding="utf-8")
    print(serialized)
