#!/usr/bin/env python3
from pathlib import Path
import argparse, subprocess, sys
import yaml

PINNED_SHA = "816c0f8aa4ab23ca1b0363282592a6441a1efd28"
TOOLS = ("direct_clip_search", "corpus_builder", "clip_search")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--openmontage-dir",required=True,type=Path)
    root=ap.parse_args().openmontage_dir.resolve()
    manifest=root/"pipeline_defs"/"hybrid.yaml"
    if not manifest.is_file():
        raise SystemExit(f"Missing manifest: {manifest}")
    sha=subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],text=True).strip()
    if sha != PINNED_SHA:
        raise SystemExit(f"Unexpected OpenMontage revision {sha}; expected {PINNED_SHA}")
    original=manifest.read_text(encoding="utf-8")
    start=original.find("\n  - name: assets\n")
    end=original.find("\n  - name: edit\n",start+1)
    if start<0 or end<0:
        raise SystemExit("Could not isolate hybrid assets stage; no changes made.")
    stage=original[start:end]
    for field in ("optional_tools","tools_available"):
        marker=f"    {field}:\n"
        pos=stage.find(marker)
        if pos<0: raise SystemExit(f"Missing assets.{field}; no changes made.")
        insert=pos+len(marker)
        missing=[t for t in TOOLS if f"      - {t}\n" not in stage[insert:]]
        stage=stage[:insert]+"".join(f"      - {t}\n" for t in missing)+stage[insert:]
    updated=original[:start]+stage+original[end:]
    updated=updated.replace("  max_wall_time_minutes: 12\n","  max_wall_time_minutes: 60\n",1)
    data=yaml.safe_load(updated)
    assets=next(s for s in data["stages"] if s["name"]=="assets")
    for field in ("optional_tools","tools_available"):
        if not all(t in assets.get(field,[]) for t in TOOLS):
            raise SystemExit(f"Validation failed: {field}")
    if data["orchestration"]["max_wall_time_minutes"] != 60:
        raise SystemExit("Long-form timeout patch did not validate")
    if updated != original: manifest.write_text(updated,encoding="utf-8")
    print(f"PASS: hybrid assets tools patched at OpenMontage {sha}")
    return 0

if __name__=="__main__":
    sys.exit(main())
