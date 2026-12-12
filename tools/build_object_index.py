#!/usr/bin/env python3
"""Auto-generate the object ID index for the Object IDs Editor mod.

Reads the community-maintained source datasets (blocks.json, objects.json from
jozsefsallai/GDBrowser) plus the documented reference table in resources/objects.json,
and produces resources/objects-full.json — a single merged, id-keyed lookup with:

  - every ID the sources name (category + name + notes),
  - coverage stats (how much of 1-4539 is known),
  - the skipped/hidden history from the documented reference.

Run: python3 tools/build_object_index.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "resources"
SOURCES = [
    (RES / "../tools/sources/objects.json", "community: objects"),
    (RES / "../tools/sources/blocks.json", "community: blocks"),
]
DOC = ROOT / "objects.json"
OUT = RES / "objects-full.json"

# Categories we get from the community blocks.json; kept verbatim
# (no vanity renaming) so the data is unambiguous.

known = {}  # id -> record


def remember(raw_id, category, name, source, note=None):
    """Keep the most complete record; never overwrite a better name."""
    if raw_id is None:
        return
    try:
        i = int(raw_id)
    except (TypeError, ValueError):
        return
    if not (1 <= i <= 9999):
        return
    rec = known.get(str(i))
    if rec is None:
        known[str(i)] = {
            "id": i,
            "category": category,
            "name": name,
            "source": source,
            "notes": note or "",
        }
        return
    # Multiple sources: keep both, never overwrite data with empty
    if name and (not rec["name"] or rec["name"] != name):
        rec["alt_name"] = name
    if note:
        rec["notes"] = (rec["notes"] + "; " + note).strip("; ").strip() if rec["notes"] else note


def main():
    # 1) community objects.json: portals / orbs / triggers / misc
    for path, source in SOURCES:
        data = json.loads(path.read_text())
        if "objects.json" in path.name:
            for category, sub in data.items():
                if category == "misc":
                    for sub_cat, ids in sub.items():
                        if not isinstance(ids, list) or not ids:
                            continue
                        kind = ids[0]
                        for raw in ids[1:]:
                            remember(raw, f"misc/{sub_cat}", kind, source)
                else:
                    for raw, name in sub.items():
                        remember(raw, category, name, source)
        else:  # blocks.json: family -> [ids]
            for category, ids in data.items():
                for raw in ids:
                    remember(raw, f"block/{category}", category, source)

    # 2) documented notes (library of geometria via resources/objects.json)
    if DOC.exists():
        doc = json.loads(DOC.read_text())
        for raw_id, rec in doc.get("known_ids", {}).items():
            i = rec.get("id", raw_id)
            name = rec.get("name") or ""
            note = rec.get("notes") or ""
            remember(i, "documented", name, "documented", note)

    # 3) emit merged table
    out = {
        "name": "Geometry Dash — full object ID index",
        "generated_by": "tools/build_object_index.py",
        "max_id": 4539,
        "sources": {
            "community": "jozsefsallai/GDBrowser misc/{blocks,objects}.json (community-maintained)",
            "documented": "Library of Geometria object ID reference",
        },
        "by_id": {k: known[k] for k in sorted(known, key=int)},
        "coverage": {
            "known_ids": len(known),
            "max_id": 4539,
            "known_coverage_pct": round(100.0 * len(known) / 4539, 2),
            "documented_ids": sum(1 for v in known.values() if v["source"] == "documented"),
            "community_ids": sum(1 for v in known.values() if v["source"].startswith("community")),
        },
    }
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False))
    print(f"wrote {OUT}")
    print(f"coverage: {out['coverage']['known_ids']} / 4539 documented "
          f"({out['coverage']['known_coverage_pct']}%) "
          f"— community {out['coverage']['community_ids']}, documented {out['coverage']['documented_ids']}")
    print(f"categories: {len({v['category'] for v in known.values()})}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
