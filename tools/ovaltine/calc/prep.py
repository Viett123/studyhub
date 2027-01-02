"""Adds the 185 multiple-choice questions "Final Exam Prep" (deck of 1 Jan 2027, prep.json) to the exam topics of content/ovaltine/calc.json.
Run after build.py, from the repo folder: python3 tools/ovaltine/calc/prep.py   Can be run again safely."""
import json,re,sys; from pathlib import Path
H=Path(__file__).resolve().parents[3]; sys.path.insert(0,str(Path(__file__).parent))
from prep_check import check; from hints import HINTS
C=json.loads((Path(__file__).parent/'prep.json').read_text('utf-8')); n,bad=check(C)
if bad: print(*bad,sep='\n'); sys.exit('wrong answers')
f=H/'content/ovaltine/calc.json'; raw=f.read_text('utf-8'); d=json.loads(raw); d['q']=[q for q in d['q'] if not q['id'].startswith('fp-')]
X='Volumes from cross-sections'; idx={t['n']:i for i,t in enumerate(d['tp'])}
if X not in idx: idx[X]=len(d['tp']); d['tp'].append({'n':X,'c':6})
if idx[X] not in d['ex']: d['ex'].append(idx[X])
for t in d['tp']: t['h']=HINTS[t['n']]
SET=[("L'Hospital's Rule","L'Hôpital's rule",80),("Newton's Method","Newton's method",80),('Absolute Maximum and Minimum','Absolute maximum and minimum',90),('Related Rates','Related rates',65),('Mean Value Theorem',"Rolle's and Mean Value Theorems",60),('Taylor and Maclaurin Series','Taylor and Maclaurin series',75),
 ('Fundamental Theorem of Calculus','Definite integrals',75),('Midpoint and Trapezoidal Rules','Numerical integration',90),('Improper Integrals','Improper integrals',85),('Area and Volume','Area between curves',85)]
OTHER={**{f'07-{i}':'Derivative of an integral' for i in range(15,22)},'09-02':'Do improper integrals converge?','09-03':'Do improper integrals converge?',**{f'10-{i}':'Volumes with discs and washers' for i in (10,11,12,13,14,15,16,17,23,24,25)},**{f'10-{i}':X for i in range(18,23)}}
BASIC='10-18 10-19 10-21'.split()
def clean(h):
    h=h.replace('\xa0',' ').replace(' '," "); h=re.sub(r'<div style[^>]*>(.*?)</div>',r'<p>\1</p>',h,flags=re.S); h=re.sub(r'<img src="([\w.-]+)"[^>]*>',r'<img src="content/ovaltine/img/\1" alt="Figure for this question" loading="lazy">',h)
    h=re.sub(r'<p>((?:(?!</p>).)*?)(<table.*?</table>)\s*</p>',r'<p>\1</p>\2',h,flags=re.S); return h.strip()
new=[]
for z in C:
    i=z['id']; name,top,t=SET[int(i[:2])-1]; top=OTHER.get(i,top); g=idx[top]; sol=clean(z['sol']); main,rest=sol.split('<p><b>Why the other answers are wrong</b></p>'); m=re.match(r'<p><b>Answer:</b>(.*?)</p>',main,re.S); a=m[1].strip(); main=main[m.end():].strip()
    lst,key=re.match(r'\s*(<ul>.*?</ul>)\s*(.*)',rest,re.S).groups(); steps=[s for s in re.split(r'(?<=</p>)\s*(?=<p>)',main) if s]
    o=[clean(x) for x in z['o']]; flat=[re.sub(r'\\[a-z]+|[{}()\\$]','',x) for x in o]; col=max(map(len,flat))>18 or any('\\int' in x or '\\sum' in x for x in o)
    q={'id':'fp-'+i,'c':d['tp'][g]['c'],'q':clean(z['q']),'a':f'<p>{a}</p>','e':steps+['<p><b>Why not the others?</b></p>'+lst]+([key] if key else []),'s':f'Final Exam Prep, {name} no. {int(i[3:])}','t':t,'g':[g],'p':[{'s':{'t':'pick','o':o,'v':z['v'],**({'col':1} if col else {})}}]}
    if i in BASIC: q['b']=1
    new.append(q)
M=[q for q in d['q'] if d['chapters'][q['c']].get('exam')]; d['q']=[q for q in d['q'] if not d['chapters'][q['c']].get('exam')]+new+M
for i,c in enumerate(d['chapters']): c['n']=sum(q['c']==i for q in d['q'])
f.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+('\n' if raw.endswith('\n') else ''),'utf-8')
print(n,'answers recalculated,',len(new),'questions added,',len(d['q']),'in the deck')
