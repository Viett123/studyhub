"""Adds the Stewart questions (bank1, bank2) and 4 mock tests to content/ovaltine/calc.json, and a worked example plus exercises to the ten
exam lessons in content/calc.json. Run last, from the repo folder: python3 tools/ovaltine/calc/build.py   (needs sympy, about a minute)."""
import json,re,sys; from pathlib import Path
H=Path(__file__).resolve().parents[3]; sys.path.insert(0,str(Path(__file__).parent))
import bank1,bank2; from dsl import Q,BAD; from stewart8 import source; from hints import HINTS
if BAD: print(*BAD,sep='\n'); sys.exit('wrong answers')
f=H/'content/ovaltine/calc.json'; raw=f.read_text('utf-8'); d=json.loads(raw)
d['q']=[q for q in d['q'] if not q['id'].startswith('st-')]; d['chapters']=[c for c in d['chapters'] if not c.get('exam')]
idx={t['n']:i for i,t in enumerate(d['tp'])}
for n,c in (('Taylor and Maclaurin series',0),('Improper integrals of Type 2',5),("Simpson's rule",5)):
    if n not in idx: idx[n]=len(d['tp']); d['tp'].append({'n':n,'c':c})
by={q['id']:q for q in d['q']}
for q in d['q']: # where the deck's questions come from, with the numbers of the course book (8th edition)
    m=re.match(r'c(\d)([ab]?)-s\d+',q['id'])
    q['s']=source(q['id']) or (f'Lecture slides, chapter {m[1]}{m[2]}' if m else q['s'])
for i in 'c5-s20 c5-s23 c5-h7.7-15c c5-h7.7-32a'.split(): by[i]['g']=[idx["Simpson's rule"]] # the final asks for the midpoint and the trapezoidal rule only
for i in 'c5-s31 c5-s32 c5-s33 c5-s34 c5-s35 c5-h7.8-36 c5-h7.8-44 c5-h7.8-67'.split(): by[i]['g']=[idx['Improper integrals of Type 2']]; by[i].pop('b',None)
for i in ('c4-s16','c4-s17'): by[i].pop('b',None); by[i]['t']=240 # the rule three times and a 0^0 limit are no basics
by['c5-s34']['b']=1; base=len(d['chapters'])
for k in range(1,5): d['chapters'].append({'name':f'Mock test {k}','exam':1,'n':10})
T={'pick':30,'x':60,'set':60,'none':50}
def html(s):
    out=[]
    for i,z in enumerate(re.split(r'(\\\[.*?\\\])',s,flags=re.S)):
        if z.strip(): out.append(z if i%2 else f'<p>{z.strip()}</p>')
    return '\n'.join(out).replace('<p>.</p>','')
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def ans(q):
    if not q['p']: return '<p>See the solution.</p>'
    r=[]
    for p in q['p']:
        s=p['s']; v={'none':lambda:'It diverges.' if p.get('u')=='Divergent' else 'No finite value.','pick':lambda:esc(s['o'][s['v']])+'.'}.get(s['t'],lambda:r'\('+(p.get('l','')+' ' if p.get('l') and s['t']!='pick' else '')+s['v']+r'\)'+(' '+esc(p['r']) if p.get('r') else ''))()
        r.append((esc(p['x'])+' ' if p.get('x') else '')+v)
    return '<p>'+'<br>'.join(r)+'</p>'
new=[]
for q in Q:
    c=base+q['mock']-1 if q['mock'] else d['tp'][idx[q['topic']]]['c']
    z={'id':q['id'],'c':c,'q':html(esc(q['q'])),'a':ans(q),'e':[html(f'<b>{esc(a)}.</b> {esc(b)}') for a,b in q['steps']]+[f"<p><b>Careful:</b> {esc(q['trap'])}</p>"],'s':q['src'],'t':min(420,max(60,sum(T[p['s']['t']] for p in q['p'])+30)) if q['p'] else 150,'g':[idx[q['topic']]]}
    if q['p']: z['p']=[{k:v for k,v in p.items()} for p in q['p']]
    if q['basic'] and not q['mock']: z['b']=1
    if q['id'] in ('st-m1-5','st-m1-10','st-m3-5'): z['r']=2 # another question since 30 Dec 2026: an old result doesn't count for it
    new.append(z)
key=lambda z:(z['c'],int(z['id'].split('-')[-1]) if z['c']>=base else 0); d['q']+=sorted(new,key=key)
for i,c in enumerate(d['chapters']): c['n']=sum(q['c']==i for q in d['q'])
for t in d['tp']: t['h']=HINTS[t['n']] # used by "I'm stuck"
for q in d['q']:
    if q['id'] in ('st-6.8-19','st-6.8-24'): q['b']=1
d['ex']=[idx[n] for n in ("L'Hôpital's rule","Newton's method",'Absolute maximum and minimum','Related rates',"Rolle's and Mean Value Theorems",'Taylor and Maclaurin series','Definite integrals','Derivative of an integral','Numerical integration','Improper integrals','Do improper integrals converge?','Area between curves','Volumes with discs and washers')]
f.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':'))+('\n' if raw.endswith('\n') else ''),'utf-8')
# ---------- lessons: (worked example, {exercise: three hints})
L={'A5':('6.8-57',{'6.8-14':['What do the top and the bottom become at x = 0?','Both are 0, so differentiate each one on its own. The inside 3x and 2x give a factor.','The derivative of tan 3x is 3·sec²3x. Now put x = 0.'],'6.8-51':['Two parts run to infinity. Can the rule work on a difference?','Bring both onto the common bottom (x − 1)·ln x first.','Then it is 0/0. You need the rule twice.'],'6.8-59':['Look at the base and the exponent separately. Which form is it?','Call the expression y and look at ln y.','ln y = ln(1 − 2x)/x is 0/0. At the end undo the logarithm.']}),
 'A6':('3.8-9',{'3.8-8':['Write down f and its derivative first.','x₂ = x₁ − f(x₁)/f′(x₁). At x₁ = −1 all powers are ±1.','Use the unrounded x₂ for the next step.'],'3.8-15':['Newton solves f(x) = 0. Bring everything to one side.','f(x) = sin x − x², f′(x) = cos x − 2x. Calculator in radians.','Repeat until six decimals stay the same.']}),
 'A2':('3.1-47',{'3.1-50':['Which numbers inside the interval make the derivative 0?','Chain rule: 3(t² − 4)²·2t. That is 0 for t = 0 and t = ±2.','Compare f at the critical numbers inside and at both ends.'],'3.1-55':['Differentiate both parts. The second needs the chain rule.','Use cos 2t = 1 − 2sin²t, then factor.','sin t = 1/2 inside the interval. Then compare three values.']}),
 'A1':('2.8-29',{'2.8-15':['Draw the pole, the man and the tip of the shadow. What distances change?','The big and the small triangle are similar: 15/y = 6/(y − x).','Solve for y first. Then differentiate.'],'2.8-23':['How far apart are the ships in the north-south direction after t hours?','They move apart at 35 + 25 km/h, and stay 100 km apart sideways. Pythagoras.','Differentiate z² = 100² + (60t)², then put t = 4.']}),
 'A3':('3.2-12',{'3.2-6':['Compare f at both ends first. Are they equal?','Rolle promises a c with f′(c) = 0.','3c² − 4c − 4 = 0 has two solutions. Which one is inside (−2, 2)?'],'3.2-17':['The theorem has conditions. Check them before you calculate.','Where is (x − 3)⁻² undefined?','Is that number inside [1, 4]?']}),
 'D5':('11.10-5',{'11.10-8':['You need f, f′, f″, … at x = 1.','They are 0, 1, −1, 2, −6.','Divide each one by n! and multiply by (x − 1)ⁿ.'],'11.10-73':['Which known series has n! in the bottom?','eᵘ = Σ uⁿ/n!.','Write (−1)ⁿx⁴ⁿ as one bracket to the power n.']}),
 'I4':('4.3-15',{'4.3-13':['You don\'t need to integrate anything.','Put the upper limit in for t …','… and multiply by the derivative of 1/x.'],'4.3-29':['No rule for a quotient here. Can you split the fraction?','2x^(−1/2) + x^(3/2).','Add 1 to each exponent and divide by the new exponent.']}),
 'I5':('7.7-16',{'7.7-3':['How wide is one strip?','Trapezoid: the points 0, 0.25, 0.5, 0.75, 1. Midpoint: 0.125, 0.375, 0.625, 0.875.','In the trapezoidal rule the inner values count twice. Radians.'],'5.2-44':['Volume = integral of the cross-section area.','n = 5 strips on 10 m: each is 2 m wide.','Which measurements lie in the middle of each strip?']}),
 'I6':('7.8-8',{'7.8-9':['Replace ∞ by t. What is the antiderivative of e^(−5p)?','−e^(−5p)/5, from 2 to t.','What happens to e^(−5t) when t grows?'],'7.8-17':['Factor the bottom. Partial fractions?','1/(x² + x) = 1/x − 1/(x + 1).','Put the two logarithms together before you take the limit.']}),
 'G1':('5.1-12',{'5.1-14':['Where do the curves meet?','x² = 4x − x² gives 0 and 2. Test x = 1: which one is on top?','Integrate top minus bottom.'],'5.1-24':['Do the curves cross between 0 and π?','cos x = 1 − cos x at x = π/3.','Two integrals. The top and bottom swap at π/3.']}),
 'G2':('5.2-5',{'5.2-4':['Cut at right angles to the x-axis. What shape is a slice?','A disc with radius √(25 − x²).','Squaring removes the root. Integrate from 2 to 4.'],'5.2-8':['The region doesn\'t touch the axis everywhere. Disc or washer?','Outer radius 6 − x², inner radius 2.','Limits: 6 − x² = 2.']})}
CHECKS={ # "does it fit?" for the walkthrough of every textbook exercise in the lessons
 '11.10-8':'Put 1.1 in: 0.1 − 0.005 + 0.000333 − 0.000025 = 0.095308, and ln 1.1 = 0.095310.','11.10-73':'x = 0 gives 1 on both sides. For x = 0.5 the first three terms give 0.93945, and e^(−0.0625) = 0.93941.',
 '2.8-15':'The tip is faster than the man (8.3 against 5 ft/s), because the shadow gets longer.','2.8-23':'It is a bit less than 35 + 25 = 60, because the ships are not in one line.',
 '3.1-50':'f(t) can\'t be below (0 − 4)³ = −64, because t² is never negative.','3.1-55':'Test both sides of π/6 ≈ 0.52: f(0.4) ≈ 2.56 and f(0.6) ≈ 2.58, both below 2.598.',
 '3.2-6':'c = 2 is a solution too, but it is the end of the interval and not inside.','3.2-17':'The two sides really never match: f(4) − f(1) = 1 − 1/4 = 3/4, and f′(x) = 1/4 has only the solution x = 1, which is not inside.',
 '6.8-14':'x = 0.001 gives 1.500006.','6.8-51':'x = 1.001 gives 0.50008.','6.8-59':'x = 0.001 gives 0.998¹⁰⁰⁰ ≈ 0.1351, and e⁻² ≈ 0.1353.',
 '3.8-8':'The root itself is −4^(1/7) ≈ −1.2190. After two steps we are on the way.','3.8-15':'sin 0.876726 ≈ 0.768649 and 0.876726² ≈ 0.768648.',
 '4.3-13':'When x grows, 1/x gets smaller, so the area shrinks. The minus fits.','4.3-29':'The function is 3 at x = 1 and 9 at x = 4, over a width of 3. So the area lies between about 9 and 27. 16.4 fits.',
 '7.7-3':'The exact value is about 0.904524. It lies between the two estimates.','5.2-44':'The areas are about 0.58 m² on average, times 10 m gives 5.8 m³.',
 '7.8-9':'The value is about 0.000009. The function is already tiny at p = 2.','7.8-17':'1/(x² + x) is smaller than 1/x², and that integral is 1. ln 2 ≈ 0.693 is less.',
 '5.1-14':'The region fits into a rectangle 2 wide and 4 high. 8/3 is well below 8.','5.1-24':'Both parts are positive and add up to about 4.51. One integral without the split would give −π.',
 '5.2-4':'The radius falls from √21 to 3. So the volume lies between 2·9π and 2·21π, which is 18π and 42π. 94π/3 ≈ 31.3π fits.','5.2-8':'A ring with the largest size everywhere would have the volume π(36 − 4)·4 = 128π. 384π/5 = 76.8π is less.'}
g=H/'content/calc.json'; rc=g.read_text('utf-8'); c=json.loads(rc); B={q['id'][3:]:q for q in Q}
inl=lambda s:re.sub(r'\\\[(.*?)\\\]',lambda m_:r'\('+r'\displaystyle '+m_[1]+r'\)',s,flags=re.S).strip()
for t in c['topics']:
    if t['id'] not in L: continue
    ex,hs=L[t['id']]; t['exercises']=[e for e in t['exercises'] if not str(e.get('src','')).startswith('Stewart ')]; E_=t['example']; cut=next((i for i,z in enumerate(E_) if isinstance(z,dict) and str(z.get('h','')).startswith('From the textbook')),None); t['example']=E_[:cut] if cut is not None else E_
    q=B[ex]; t['example']+=[{'h':f"From the textbook ({q['src']})"},inl(q['q']),{'ul':[f'**{a}.** {inl(b)}' for a,b in q['steps']]}]
    for k,h in hs.items():
        q=B[k]; t['exercises'].append({'q':inl(q['q']),'src':q['src'],'hint':h,'a':[f'**{a}.** {inl(b)}' for a,b in q['steps']],'walk':{'steps':[{'t':a,'b':inl(b)} for a,b in q['steps']],'check':CHECKS[k],'trap':q['trap']},'p':q['p']})
s=json.dumps(c,ensure_ascii=False,indent=1) if rc[:3]=='{\n ' else json.dumps(c,ensure_ascii=False,separators=(',',':')) if rc[:6]=='{"id":' else json.dumps(c,ensure_ascii=False)
g.write_text(s+('\n' if rc.endswith('\n') else ''),'utf-8')
print(len(new),'questions,',len(d['q']),'in the deck; lessons:',len(L))
