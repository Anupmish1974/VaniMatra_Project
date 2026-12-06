"""Adaption से डाउनलोड की फ़ाइल (CSV/JSON/JSONL) को instruction/response JSONL में बदलता है।
उपयोग: python convert_adaption.py <डाउनलोड_फ़ाइल>   ->  data/improved_dataset_adaption.jsonl"""
import sys, json, csv, os
p=sys.argv[1]; rows=[]
if p.endswith(".csv"):
    rows=list(csv.DictReader(open(p,encoding="utf-8-sig")))
else:
    t=open(p,encoding="utf-8").read().strip()
    rows=json.loads(t) if t.startswith("[") else [json.loads(l) for l in t.splitlines() if l.strip()]
def pick(r,names):
    for n in names:
        if n in r and r[n]: return str(r[n]).strip()
    return ""
out=[]
for r in rows:
    q=pick(r,["prompt","instruction","question"]); a=pick(r,["completion","response","answer","adapted_completion"])
    if q and a: out.append({"instruction":q,"response":a})
os.makedirs("data",exist_ok=True)
with open("data/improved_dataset_adaption.jsonl","w",encoding="utf-8") as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+"\n")
print(len(out),"पंक्तियाँ सहेजीं; कॉलम:",list(rows[0].keys()) if rows else None)
