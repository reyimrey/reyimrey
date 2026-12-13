#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OM="$ROOT/.openmontage"
PIN="816c0f8aa4ab23ca1b0363282592a6441a1efd28"
sudo apt-get update
sudo apt-get install -y ffmpeg fonts-dejavu-core fonts-liberation
if [ ! -d "$OM/.git" ]; then git clone https://github.com/OpenMontageInc/OpenMontage.git "$OM"; fi
git -C "$OM" fetch origin "$PIN"
git -C "$OM" checkout --detach "$PIN"
make -C "$OM" install
if [ -f "$OM/remotion-composer/package-lock.json" ]; then npm --prefix "$OM/remotion-composer" ci; else npm --prefix "$OM/remotion-composer" install; fi
"$OM/.venv/bin/python" -m pip install piper-tts
if [ ! -f "$OM/.env" ]; then cp "$OM/.env.example" "$OM/.env"; fi
"$OM/.venv/bin/python" "$ROOT/scripts/prepare_openmontage.py" --openmontage-dir "$OM"
cd "$OM"
.venv/bin/python - <<'PY'
import json
from tools.tool_registry import registry
registry.discover()
summary=registry.provider_menu_summary()
direct=registry.get("direct_clip_search")
print(json.dumps({"composition_runtimes":summary.get("composition_runtimes"),"capabilities":summary.get("capabilities"),"stock_sources":direct.get_info().get("source_provider_menu") if direct else None},indent=2))
if direct is None: raise SystemExit("direct_clip_search unavailable")
PY
echo "OpenMontage installed and preflight complete. No paid keys configured."
