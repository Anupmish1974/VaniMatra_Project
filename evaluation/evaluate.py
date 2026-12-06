"""असली before/after मापन। उपयोग: python evaluation/evaluate.py data/seed_dataset.jsonl data/improved_dataset_adaption.jsonl
Adaption से डाउनलोड किया डेटासेट JSONL में बदलकर (instruction/response कॉलम) दें।"""
import json, re, sys
CUES = ["जा सकते","संपर्क","वेबसाइट",".gov.in","CSC","हेल्पलाइन","आवेदन","पोर्टल","बैंक","पंचायत","कॉल"]
def load(p): return [json.loads(l) for l in open(p,encoding="utf-8") if l.strip()]
def m(rows):
    n=len(rows); r=[x["response"] for x in rows]
    dev=lambda s: len(re.findall(r"[\u0900-\u097F]",s))/max(1,len(re.sub(r"\s","",s)))
    return {
     "औसत शब्द":sum(len(s.split()) for s in r)/n,
     "अंक/राशि वाले उत्तर %":100*sum(bool(re.search(r"[0-9०-९]",s)) for s in r)/n,
     "अगला कदम/कहाँ जाएँ बताने वाले %":100*sum(any(c in s for c in CUES) for s in r)/n,
     "स्टेप/बुलेट संरचना %":100*sum(bool(re.search(r"(^|\n)\s*(\d+[.)]|[-•*])",s)) for s in r)/n,
     "विनम्र अभिवादन %":100*sum(any(w in s for w in ["नमस्ते","जी","कृपया"]) for s in r)/n,
     "देवनागरी अनुपात %":100*sum(dev(s) for s in r)/n,
    }
a,b=load(sys.argv[1]),load(sys.argv[2]); A,B=m(a),m(b)
out=["| मापदंड | पहले (seed) | बाद (Adaption) | बदलाव |","|---|---|---|---|"]
for k in A: out.append(f"| {k} | {A[k]:.1f} | {B[k]:.1f} | {B[k]-A[k]:+.1f} |")
out.append(f"\nपंक्तियाँ: seed={len(a)}, improved={len(b)}")
t="\n".join(out); print(t); open("evaluation/auto_metrics.md","w",encoding="utf-8").write(t)
