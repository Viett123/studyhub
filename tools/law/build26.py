"""Law 2.14: chapters 7-9, quizzes, class sheets, Demo Test. python3 build26.py <content folder with the old files> <out folder>"""
import json, sys, re, random
sys.path.insert(0, __file__.rsplit('/',1)[0])
import ch7, ch8, ch9, class_sheets, class_sheets2
from quiz import own_text
SRC, OUT = sys.argv[1], sys.argv[2]; HERE = __file__.rsplit('/',1)[0]
Q = json.load(open(HERE+'/quiz/source.json'))
c = json.load(open(SRC+'/law.json')); x = json.load(open(SRC+'/extra/law.json')); ix = json.load(open(SRC+'/index.json'))
clean = lambda s: re.sub(r'\s+',' ',s).strip()
# parts
new = ["Impact assessments","International transfers","Data protection in Vietnam"]
c['parts'] = [p for p in c['parts'] if p not in new]; i = c['parts'].index('Exam prep'); c['parts'][i:i] = new
# lessons
L = {**ch7.LESSONS, **ch8.LESSONS, **ch9.LESSONS} if isinstance(ch7.LESSONS, dict) else {l['id']:l for m in (ch7,ch8,ch9) for l in m.LESSONS}
x['newTopics'] = [t for t in x['newTopics'] if t['id'] not in L] + list(L.values())
x['prereq'].update({"D1":["R4","E3"],"D2":["D1"],"T1":["P2","R5"],"T2":["T1"],"T3":["T2"],"V1":["G1","K1"],"V2":["V1","S3"],"V3":["V2","D1"],"V4":["V3","T1"]})
# class sheets
def listed(e):
    """long questions with (1) (2) (3) ... become a real list under the question"""
    if e.get('pre'): return e
    q = e['q']; first = re.search(r'(?<!\*)\(1\) ', q); lf = re.search(r'\*\*\[2\]\*\*', q)
    if lf:
        parts = re.split(r'\s*(?=\*\*\[\d\]\*\*)', q[lf.start():]); e['q'] = q[:lf.start()].strip(); e['pre'] = {"ul":[p.strip() for p in parts if p.strip()]}; return e
    if not first: return e
    head, rest, items, n = q[:first.start()].strip(), q[first.end():], [], 2
    while True:
        i = rest.find(f' ({n}) ')
        if i < 0: items.append(rest.strip()); break
        items.append(rest[:i].strip()); rest = rest[i+len(f' ({n}) '):]; n += 1
    if len(items) >= 5: e['q'] = head; e['pre'] = {"ol": items}
    return e
base = {t['id']:t for t in c['topics']}
for add in (class_sheets.ADD, class_sheets2.ADD2):
    for tid, ex in add.items():
        ex = [listed(e) for e in ex]
        o = x['topics'].setdefault(tid, {}); cur = o.get('exercises') or base[tid]['exercises']
        o['exercises'] = [e for e in cur if e['q'] not in [n['q'] for n in ex]] + ex
# quizzes
def right(q): return clean(q['fb'].split('The correct answer is:',1)[1]) if 'The correct answer is:' in (q.get('fb') or '') else None
bank = []
def read(name, fkey, pre, label):
    qs = Q[fkey]
    for line in open(f'{HERE}/quiz/{name}.txt', encoding='utf8'):
        if not line.strip(): continue
        n, topic, key, w1, w2, w3, h1, h2 = line.rstrip('\n').split('|'); q = qs[int(n)-1]; n = int(n)
        o = [clean(a) for a in q['o']]
        if name=='principles2' and n==39: o = [re.sub(r' 1\.$','',a) for a in o]; r = next(a for a in o if a.startswith('Keep only the email'))
        else: r = right(q)
        m = [a for a in o if a.rstrip('.')==r.rstrip('.')]
        assert len(m)==1 and len(o)==4, (name,n,r,o)
        wrong = [a for a in o if a!=m[0]]
        bank.append({"id":f"{pre}-{n}","topic":topic,"q":re.sub(r'^\d+\.\s+','',clean(q['q'])),"options":m+wrong,"why":"","key":[key],"whyNot":[None,w1,w2,w3],"hint":[h1,h2],"src":f"{label} · Q{n}","verified":True})
read('principles2','GDPR_Principles_Quiz_2.txt','pq2','Principles Quiz 2')
read('dpia','GDPR_Quiz_on_DPIA.txt','dpia','DPIA quiz')
read('remedies','GDPR_Remedies_Liability_and_Compensation.txt','rem','Remedies quiz')
read('vietnam','In-Class_Activity_for_Chapter_09.txt','vn','Chapter 9 class activity')
for lst, pre, label in ((own_text.TR,'tr','Transfer quiz, in words'),(own_text.SQ,'sq','Slide quick quiz')):
    for n,(t,q,o,k,w,h) in enumerate(lst,1): bank.append({"id":f"{pre}-{n}","topic":t,"q":q,"options":o,"why":"","key":[k],"whyNot":[None]+w,"hint":h,"src":f"{label} · {n}","verified":True})
ids = {b['id'] for b in bank}; assert len(ids)==len(bank)
x['mcq'] = [m for m in x['mcq'] if m['id'] not in ids] + bank
# demo test
dq = []
for line in open(HERE+'/quiz/demo.txt', encoding='utf8'):
    if not line.strip(): continue
    n, topic, a = line.rstrip('\n').split('|'); q = Q['Demo_Test.txt'][int(n)-1]; o=[clean(z) for z in q['o']]; r = right(q)
    k = [i for i,z in enumerate(o) if z.rstrip('.')==r.rstrip('.')]; assert len(k)==1,(n,r,o)
    t = clean(q['q']); t = re.sub(r'^SCENARIO:\s*','**Scenario.** ',t); t = re.sub(r'\s*QUESTION:\s*','\n\n**Question.** ',t)
    dq.append({"part":"Demo Test","topic":topic,"points":2.5,"q":t,"options":o,"correct":k[0],"a":[a]})
demo = {"id":"lawDemo","title":"Lecturer's Demo Test","minutes":60,"format":"40 multiple-choice questions, 2.5 points each. The 60 minutes are our suggestion.","source":"The lecturer's Demo Test with the official answers; explanations are ours.","questions":dq}
x['mocks'] = [demo] + [m for m in x['mocks'] if m['id']!='lawDemo']
nl = len(c['topics'])+len(x['newTopics']); nq = len(c['mcq'])+len(x['mcq'])
c['sub'] = "Chapters 1–9: law, the GDPR, Vietnam's PDPL"
c['intro'] = c['intro'].replace("Six chapters: law","Nine chapters: law").replace("special categories, and remedies, liability and fines.","special categories, remedies, liability and fines, impact assessments (DPIA), international transfers, and Vietnam's own data protection law (PDPL).")
c['intro'] = c['intro'].replace(" The skill to train"," The skill to train")
co = x['course']
co['method'] = f"Multiple-choice first: a {nq}-question bank with a reason for every option, including the lecturer's class quizzes, his Demo Test as a mock exam, and a timed MCQ mock. Written answers too: the four-step scenario method (issue, rule, apply, conclusion), class sheets and written mocks. Revision only: no assignment help."
co['examNote'] = ("**Exam format (lecturer's notice): about 80% multiple choice and 20% written, 90 minutes.** Start with the **lecturer's Demo Test** (Mock exams tab): it shows how he asks. Many questions tell a story first, and all four options sound possible. Then take the **final-format mocks** (40 multiple-choice questions + 2 written scenarios). "
 "**New in chapters 7–9:** DPIA (D1, D2), international transfers (T1–T3) and Vietnam's PDPL compared with the GDPR (V1–V4). For the written part use the four-step method in **X1** and the case sheets in **R4** (LotusFit), **S3** (NordFit) and **K2** (ten privacy policies).")
# exam map
X1 = base['X1']
for b in X1['explain']:
    if isinstance(b,dict) and 'table' in b:
        for r in b['table']['rows']:
            if r[0].startswith('Accountability, by design'): r[1] = "Arts. 24, 25, 28, 30, 32, 33–34, 35–36, 37–39"; r[0] = "Accountability, by design, processors, records, security, breaches, DPIA and prior consultation, DPO"
            if r[0]=='Transfers': r[1] = "Arts. 44; 45 (adequacy); 46 (SCCs, BCRs); 47; 48 (foreign orders); 49 (derogations)"
        if any(r[0]=='Transfers' for r in b['table']['rows']) and not any('Vietnam' in r[0] for r in b['table']['rows']):
            b['table']['rows'].append(["Vietnam: Law 91/2025 (PDPL) and Decree 356/2025", "see lessons V1–V4 (scope, rights, duties, transfers, fines)"])
for t in ix:
    if t['id']=='law': t['topics']=nl; t['mcq']=nq
import os
os.makedirs(OUT+'/extra',exist_ok=True)
json.dump(c,open(OUT+'/law.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
json.dump(x,open(OUT+'/extra/law.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
open(OUT+'/index.json','w',encoding='utf8',newline='').write(json.dumps(ix,ensure_ascii=False,indent=1).replace('\n','\r\n'))  # this file has Windows line ends
print('lessons',nl,'questions',nq,'new',len(bank),'demo',len(dq))
