"""Trademark screen for every caption sold in the shop: exact-phrase search of the USPTO trademark search service
for the whole caption and for each sentence in it. A screen, not a legal clearance. Writes docs/design-clearance-data.json.
Run: python3 tools/tm_check.py"""
import json, os, re, sys, time, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import owner_hoodies as OH, owner_items as OI
URL = "https://tmsearch.uspto.gov/prod-stage-v1-0-0/tmsearch"
def search(phrase):
    body = {"query": {"bool": {"must": [{"bool": {"should": [{"query_string": {"query": '"%s"' % phrase.replace('"', ''), "default_operator": "AND",
            "fields": ["WM", "WMP_HTF", "WMP_LTF"]}}]}}]}}, "size": 60,
            "_source": ["alive", "wordmark", "registrationId", "filedDate", "internationalClass", "ownerName"]}
    for _ in range(3):
        r = subprocess.run(["curl", "-s", "-m", "40", "-X", "POST", URL, "-H", "Content-Type: application/json", "-d", json.dumps(body)], capture_output=True, text=True)
        try:
            h = json.loads(r.stdout)["hits"]; return h["totalValue"], [x["source"] for x in h["hits"]]
        except Exception:
            time.sleep(3)
    return None, []
caps = [("hoodie", r[2]) for r in OH.OWNER_HOODIES] + [("hoodie", r[2]) for r in OH.NATURAL_PRINTS] + [(OI.WORD[r[1]], r[3]) for r in OI.OWNER_ITEMS]
seen, out = set(), []
for kind, cap in caps:
    cap = re.sub(r"\s*\(.*?\)", "", cap).strip()
    parts = [cap.rstrip(".")] + [p.strip().rstrip(".") for p in re.split(r"(?<=[.:])\s+", cap) if p.strip()]
    for ph in dict.fromkeys(p for p in parts if len(p) > 3):
        key = ph.lower()
        if key in seen: continue
        seen.add(key)
        total, hits = search(ph.replace(":", "").replace("'", "").replace(",", ""))
        norm = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())
        live = [h for h in hits if h.get("alive")]
        c25 = [h for h in live if "25" in json.dumps(h.get("internationalClass", ""))]
        exact = [h for h in live if norm(h.get("wordmark")) == norm(ph)]
        out.append({"caption": cap, "item": kind, "phrase": ph, "total": total, "live": len(live),
                    "live_class25": [[h.get("wordmark"), h.get("ownerName"), (h.get("filedDate") or "")[:10], h.get("registrationId")] for h in c25][:12],
                    "live_exact_any_class": [[h.get("wordmark"), h.get("internationalClass"), h.get("ownerName")] for h in exact][:8]})
        print(ph, "|", total, "live", len(live), "c25", len(c25), "exact", len(exact), flush=True)
        time.sleep(.4)
json.dump(out, open(os.path.join(HERE, "..", "docs", "design-clearance-data.json"), "w"), indent=1)
