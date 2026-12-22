"""Print everything known about some records. Usage:
python3 game-content/tools/source.py batch-01            (every record in the batch)
python3 game-content/tools/source.py 01-001 61-004       (chosen records)"""
import json, sys
import gclib as gc

recs = gc.records()
want = []
for a in sys.argv[1:]:
    want += [r for r, v in recs.items() if v["unit"] == a] if a.startswith("batch-") else [a]
for rid in want:
    v = recs.get(rid)
    if not v:
        print(f"## {rid}: not found"); continue
    out = {"record_id": rid, "source_status": v["status"], "source_hash": v["hash"],
           "record": {k: x for k, x in v["row"].items() if x}}
    out["notes"] = [{k: x for k, x in n.items() if x and k != "id"} for n in v["notes"]]
    out["quotes"] = sorted({(f.get("exact_quote") or "") + (" => " + f["english_translation"] if f.get("english_translation") else "") for f in v["facts"] if f.get("exact_quote")})[:8]
    out["headlines_as_printed"] = [r.get("headline_as_printed") for r in v["reports"] if r.get("headline_as_printed")]
    print(json.dumps(out, ensure_ascii=False))
