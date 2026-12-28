"""Bodhi Storage Registry Validator — Verifies all 9 Setup Registries, Templates & Naming Constitution."""

from __future__ import annotations

import glob
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

REQUIRED_REGISTRIES: tuple[str, ...] = (
    "naming_registry.json",
    "tree_registry.json",
    "dir_registry.json",
    "file_registry.json",
    "code_registry.json",
    "catalog_registry.json",
    "combos_registry.json",
    "customer_loyalty.json",
    "l2_experience_ledger.json",
)

CORE_NAMING_KEYS: tuple[str, ...] = (
    "engine", "kernel", "retina", "motor", "cochlea", "cortex", "synapse",
    "cell", "node", "homeostasis", "core", "contract", "atlas", "storage",
    "console", "open", "tag", "vault", "refinery", "forge", "distill",
    "golem", "oracle", "nexus", "olfactory", "tactile", "thalamus", "neuron",
    "monad", "seed", "shunya",
)

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def validate_all() -> dict[str, object]:
    root = Path(".")
    errors: list[str] = []
    checked_files: list[str] = []
    digest_hasher = hashlib.shake_256()

    # 1. Verify all 9 required registries exist and parse cleanly
    for reg in REQUIRED_REGISTRIES:
        p = root / reg
        if not p.is_file():
            errors.append(f"Missing required registry: {reg}")
            continue
        try:
            raw = p.read_bytes()
            json.loads(raw.decode("utf-8"))
            digest_hasher.update(reg.encode("utf-8") + raw)
            checked_files.append(reg)
        except Exception as exc:
            errors.append(f"Invalid JSON in {reg}: {exc}")

    # 2. Validate every other JSON in root, templates/, micro_passports/
    for pattern in ("*.json", "templates/*.json", "micro_passports/*.json"):
        for fpath in sorted(glob.glob(pattern)):
            if fpath in checked_files or fpath == "synapse_forward.json":
                continue
            try:
                raw = Path(fpath).read_bytes()
                json.loads(raw.decode("utf-8"))
                digest_hasher.update(fpath.encode("utf-8") + raw)
                checked_files.append(fpath)
            except Exception as exc:
                errors.append(f"Invalid JSON in {fpath}: {exc}")

    # 3. Validate naming_registry.json completeness & kebab-case keys
    naming_path = root / "naming_registry.json"
    keyword_count = 0
    if naming_path.is_file():
        naming = json.loads(naming_path.read_text(encoding="utf-8"))
        if not isinstance(naming, dict):
            errors.append("naming_registry.json must be a flat JSON object.")
        else:
            keyword_count = len(naming)
            missing_keys = [k for k in CORE_NAMING_KEYS if k not in naming]
            if missing_keys:
                errors.append(f"naming_registry.json missing core keywords: {missing_keys}")
            for k, v in naming.items():
                if not KEBAB_RE.match(str(k)):
                    errors.append(f"Non-kebab-case naming keyword: '{k}'")
                if not isinstance(v, str) or not v.strip():
                    errors.append(f"Empty description for naming keyword: '{k}'")

    if errors:
        for err in errors:
            print(f"🔴 [STORAGE VALIDATION ERROR] {err}")
        sys.exit(1)

    os.makedirs("synapses", exist_ok=True)
    state_path = Path("synapses/state.json")
    prev_epoch = 0
    if state_path.is_file():
        try:
            prev_epoch = int(json.loads(state_path.read_text(encoding="utf-8")).get("generation_epoch", 0))
        except Exception:
            pass
    epoch = prev_epoch + 1
    ts = int(time.time())
    registry_digest = digest_hasher.hexdigest(64)

    state = {
        "generation_epoch": epoch,
        "last_timestamp": ts,
        "updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "validated_json_files": len(checked_files),
        "naming_keywords_count": keyword_count,
        "quantum_cid": registry_digest,
        "status": "storage_verified",
    }
    state_path.write_text(json.dumps(state, indent=4, ensure_ascii=False) + "\n", encoding="utf-8")

    synapse = {
        "contract": "bodhi.storage.v2",
        "identity": "100048777766367/storage",
        "epoch": epoch,
        "timestamp": ts,
        "validated_json_files": len(checked_files),
        "naming_keywords_count": keyword_count,
        "cid": registry_digest,
    }
    Path("synapse_forward.json").write_text(json.dumps(synapse, indent=4, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"🟢 [STORAGE VALIDATOR] Toàn vẹn 100%! Đã kiểm định {len(checked_files)} tệp JSON & {keyword_count} từ khóa định danh (CID: {registry_digest[:16]}...).")
    return state


if __name__ == "__main__":
    validate_all()
