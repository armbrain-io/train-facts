"""What still needs making. Usage: python3 game-content/tools/worklist.py [event-cards|articles]"""
import sys
import gclib as gc

products = sys.argv[1:] or ["event-cards", "articles"]
recs = gc.records()
for product in products:
    have, stale = set(), set()
    for _, _, item, _ in gc.load_items(product):
        for rid, h in ((item or {}).get("source_hash") or {}).items():
            have.add(rid)
            if rid in recs and recs[rid]["hash"] != h:
                stale.add(rid)
    print(f"== {product}: {len(have & set(recs))}/{len(recs)} records covered, {len(stale)} out of date")
    for u in gc.units():
        ids = [r for r, v in recs.items() if v["unit"] == u]
        missing = [r for r in ids if r not in have]
        old = [r for r in ids if r in stale]
        if missing or old:
            held = gc.live_claim(product, u)
            print(f"  {u}: {len(missing)} missing, {len(old)} out of date" + (f"  [claimed: {held}]" if held else "  [free]"))
