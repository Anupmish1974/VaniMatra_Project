import json, os, math
from collections import Counter
import gradio as gr
D=os.path.join(os.path.dirname(__file__),"..","data")
def load(n):
    p=os.path.join(D,n)
    return [json.loads(l) for l in open(p,encoding="utf-8") if l.strip()] if os.path.exists(p) else []
SEED,IMP=load("seed_dataset.jsonl"),load("improved_dataset_adaption.jsonl")
def grams(s,n=3):
    s=" ".join(s.lower().split()); return Counter(s[i:i+n] for i in range(max(1,len(s)-n+1)))
def cos(a,b):
    d=sum(a[k]*b.get(k,0) for k in a); return d/(math.sqrt(sum(v*v for v in a.values()))*math.sqrt(sum(v*v for v in b.values()))+1e-9)
def answer(q,rows):
    if not rows: return "डेटासेट उपलब्ध नहीं है।"
    g=grams(q); sc=[(cos(g,grams(r["instruction"]+" "+r["instruction"])),r) for r in rows]
    s,r=max(sc,key=lambda x:x[0])
    if s<0.2: return "क्षमा करें, इस सवाल की जानकारी मेरे डेटासेट में नहीं है। कृपया योजना का नाम लिखकर पूछें, या अपने नजदीकी CSC केंद्र से संपर्क करें।"
    return r["response"]
def chat(msg,hist,mode):
    if not msg.strip(): return "कृपया अपना सवाल लिखें।"
    return answer(msg,SEED if mode.startswith("पहले") else (IMP or SEED))
demo=gr.ChatInterface(chat,additional_inputs=[gr.Radio(["बाद: Adaption-सुधारा डेटा","पहले: मूल seed डेटा"],value="बाद: Adaption-सुधारा डेटा",label="डेटासेट")],
 title="वाणी मात्रा / VaniMitra — सरल हिंदी सरकारी योजना सहायक",
 description="दोनों डेटासेट की तुलना करें: मूल (पहले) बनाम Adaption से सुधारा (बाद)।",
 examples=[["PM-KISAN क्या है?","बाद: Adaption-सुधारा डेटा"],["आयुष्मान कार्ड कैसे बनवाएँ?","बाद: Adaption-सुधारा डेटा"],["साइबर ठगी हो गई तो?","बाद: Adaption-सुधारा डेटा"]])
if __name__=="__main__": demo.launch()
