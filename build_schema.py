"""Afled valideringsregler af v15. Kun denne regenerering kræver PyYAML."""

import json
from pathlib import Path

import yaml

root = Path(__file__).parent
book = yaml.safe_load((root / "codebook.yaml").read_text(encoding="utf-8"))
schema = {}
for t in book["mention_types"] + book["relation_types"]:
    rules = {k: t[k] for k in ("from", "to") if k in t}
    rules["attrs"] = {
        a["id"]: [
            a.get("min", 1),
            a.get("max", 1),
            [c["id"] for c in a.get("categories", [])],
        ]
        for a in t.get("attributes", [])
    }
    schema[t["id"]] = rules
for t in ["anlaeg", "genstand"]:
    schema[t]["attrs"] = schema["levn"]["attrs"]
(root / "schema.json").write_text(
    json.dumps(schema, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
