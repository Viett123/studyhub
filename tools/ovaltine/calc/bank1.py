from dsl import *
LH,NW,MM,RR,MV,TS="L'Hôpital's rule","Newton's method",'Absolute maximum and minimum','Related rates',"Rolle's and Mean Value Theorems",'Taylor and Maclaurin series'
K='Stewart '
# ---------------------------------------------------------------- L'Hospital 6.8 (p. 500)
def form(e,x0,d):
    try: v=limit(e,x,x0,d)
    except Exception: v=nan
    return '0' if v==0 else r'\infty' if v in(oo,-oo) else tx(v)
def hop(num,den,x0,d,at):
    """L'Hopital until the quotient can be read off"""
    N_,D_=E(num),E(den); st=[]; k=0
    while True:
        fa,fb=form(N_,x0,d),form(D_,x0,d)
        if not((fa=='0' and fb=='0') or (fa==r'\infty' and fb==r'\infty')) or k>4: break
        N2,D2=diff(N_,x),diff(D_,x); k+=1
        st.append(('Check the form' if k==1 else 'Still not decided, so once more',f'Top and bottom give {m(r"\dfrac{%s}{%s}"%(fa,fb))}. Differentiate them separately: {D(r"\lim_{%s}\frac{%s}{%s}=\lim_{%s}\frac{%s}{%s}"%(at,tx(N_),tx(D_),at,tx(N2),tx(D2)))}'))
        q=simplify(N2/D2); N_,D_=fraction(q) if (fa!='0' or D2.has(1/x) or N2.has(1/x)) else (N2,D2)
    return st,k
def LIM(no,at,inner,x0,d,val,num=None,den=None,pre=None,exp_=False,f=None,**o):
    """f: the function (for the check); num/den: quotient the rule is used on; pre: rewriting steps; exp_: the answer is e^limit"""
    f=E(f or f'({num})/({den})'); L=limit(f,x,x0,d); st=list(pre or [])
    h_,k=hop(num,den,x0,d,at); st+=h_; lim_=limit(E(num)/E(den),x,x0,d)
    if k==0: BAD.append(('no rule used',no))
    st.append(('Read off the limit',f'The new quotient tends to {M(lim_)}.'))
    if exp_: st.append(('Undo the logarithm',f'That was the limit of {m(r"\ln y")}, so {m(r"y\to e^{%s}"%tx(lim_)+("" if tx(val)=="e^{%s}"%tx(lim_) else "="+tx(val)))}.'))
    part=NONE(r'\lim =',u='No finite limit') if val in('oo','-oo') else V(val,L,r'\lim =')
    if val in('oo','-oo') and L!=E(val): BAD.append((no,L))
    q=(r'\lim_{%s} %s'%(at,inner)); 
    if o.get('raw'): return q,st,part
    ask('6.8-'+no,LH,K+'6.8, no. '+no+' (p. 500)',f'Find the limit. {D(q)}',st,[part],trap=o.get('trap') or "Differentiate the top and the bottom separately. It isn't the quotient rule.",**{k:v for k,v in o.items() if k in('basic','hints','mock')})
Z='x\\to 0'; P0='x\\to 0^+'; IN='x\\to\\infty'
LIM('11','x\\to 1',r'\frac{x^3-2x^2+1}{x^3-1}',1,'+','-1/3','x**3-2*x**2+1','x**3-1',basic=1)
LIM('12','x\\to 1/2',r'\frac{6x^2+5x-4}{4x^2+16x-9}',Rational(1,2),'+','11/20','6*x**2+5*x-4','4*x**2+16*x-9',basic=1)
LIM('14',Z,r'\frac{\tan 3x}{\sin 2x}',0,'+','3/2','tan(3*x)','sin(2*x)',basic=1)
LIM('16',Z,r'\frac{x^2}{1-\cos x}',0,'+','2','x**2','1-cos(x)')
LIM('19',IN,r'\frac{\ln x}{\sqrt x}',oo,'-','0','ln(x)','sqrt(x)')
LIM('22',IN,r'\frac{\ln\sqrt x}{x^2}',oo,'-','0','ln(x)/2','x**2')
LIM('23','t\\to 1',r'\frac{t^8-1}{t^5-1}',1,'+','8/5','x**8-1','x**5-1')
LIM('24','t\\to 0',r'\frac{8^t-5^t}{t}',0,'+','ln(8)-ln(5)','8**x-5**x','x')
LIM('25',Z,r'\frac{\sqrt{1+2x}-\sqrt{1-4x}}{x}',0,'+','3','sqrt(1+2*x)-sqrt(1-4*x)','x')
LIM('30',Z,r'\frac{x-\sin x}{x-\tan x}',0,'+','-1/2','x-sin(x)','x-tan(x)')
LIM('32',IN,r'\frac{(\ln x)^2}{x}',oo,'-','0','ln(x)**2','x')
LIM('41',Z,r'\frac{\cos x-1+\frac12x^2}{x^4}',0,'+','1/24','cos(x)-1+x**2/2','x**4')
LIM('43',IN,r'x\sin(\pi/x)',oo,'-','pi','sin(pi/x)','1/x',pre=[('Turn the product into a quotient',f'The form is {m(r"\infty\cdot 0")}. Write {m(r"x\sin(\pi/x)=\dfrac{\sin(\pi/x)}{1/x}")}.')],f='x*sin(pi/x)',trap='The rule only works on a quotient. A product has to be rewritten first.')
LIM('47',IN,r'x^3e^{-x^2}',oo,'-','0','x**3','exp(x**2)',pre=[('Turn the product into a quotient',f'The form is {m(r"\infty\cdot 0")}. Write {m(r"x^3e^{-x^2}=\dfrac{x^3}{e^{x^2}}")}.')],trap='Put the exponential in the bottom with a plus sign in the exponent. The other way round it gets worse.')
LIM('51','x\\to 1',r'\left(\frac{x}{x-1}-\frac{1}{\ln x}\right)',1,'+','1/2','x*ln(x)-x+1','(x-1)*ln(x)',pre=[('Make one fraction',f'The form is {m(r"\infty-\infty")}. Common bottom: {m(r"\dfrac{x\ln x-(x-1)}{(x-1)\ln x}")}.')],trap=r'\(\infty-\infty\) is not 0. Bring it to one fraction first.')
LIM('57',P0,r'x^{\sqrt x}',0,'+','1','ln(x)','x**Rational(-1,2)',pre=[('Take the logarithm',f'The form is {m("0^0")}. With {m(r"y=x^{\sqrt x}")}: {m(r"\ln y=\sqrt x\,\ln x=\dfrac{\ln x}{x^{-1/2}}")}.')],exp_=True,f='x**sqrt(x)',trap=r'You found the limit of \(\ln y\). The answer is \(e\) to that power.')
LIM('59',Z,r'(1-2x)^{1/x}',0,'+','exp(-2)','ln(1-2*x)','x',pre=[('Take the logarithm',f'The form is {m(r"1^\infty")}. With {m(r"y=(1-2x)^{1/x}")}: {m(r"\ln y=\dfrac{\ln(1-2x)}{x}")}.')],exp_=True,f='(1-2*x)**(1/x)',trap=r'\(1^\infty\) is not 1. Take the logarithm.')
LIM('63',IN,r'x^{1/x}',oo,'-','1','ln(x)','x',pre=[('Take the logarithm',f'The form is {m(r"\infty^0")}. With {m(r"y=x^{1/x}")}: {m(r"\ln y=\dfrac{\ln x}{x}")}.')],exp_=True,f='x**(1/x)',trap=r'You found the limit of \(\ln y\). The answer is \(e\) to that power.')
def two(mock,A,B):
    st=[('(a) '+s0,b0) for s0,b0 in A[1]]+[('(b) '+s0,b0) for s0,b0 in B[1]]; pa,pb=dict(A[2]),dict(B[2]); pa['x'],pb['x']='(a)','(b)'
    ask(f'm{mock}-1',LH,f'{K}6.8 (p. 500), no. {A[3]} and {B[3]}',f'Find the limits. {D(r"\text{(a)}\quad "+A[0])}{D(r"\text{(b)}\quad "+B[0])}',st,[pa,pb],mock=mock)
def raw(no,*z,**o): return (*LIM(no,*z,raw=1,**o),no)
lnpre=lambda e,y0,l0:[('Take the logarithm',f'The form is {m(e)}. With {m("y="+y0)}: {m(r"\ln y="+l0)}.')]
two(1,raw('36','x\\to 1',r'\frac{x\sin(x-1)}{2x^2-x-1}',1,'+','1/3','x*sin(x-1)','2*x**2-x-1'),raw('67',P0,r'(1+\sin 3x)^{1/x}',0,'+','exp(3)','ln(1+sin(3*x))','x',pre=lnpre(r'1^\infty',r'(1+\sin 3x)^{1/x}',r'\dfrac{\ln(1+\sin 3x)}{x}'),exp_=True,f='(1+sin(3*x))**(1/x)'))
two(2,raw('71',Z,r'\frac{e^x-1}{x^3+4x}',0,'+','1/4','exp(x)-1','x**3+4*x'),raw('69',IN,r'\left(1+\frac2x\right)^x',oo,'-','exp(2)','ln(1+2/x)','1/x',pre=lnpre(r'1^\infty',r'\left(1+\frac2x\right)^x',r'\dfrac{\ln(1+2/x)}{1/x}'),exp_=True,f='(1+2/x)**x'))
two(3,raw('40',Z,r'\frac{e^x-e^{-x}-2x}{x-\sin x}',0,'+','2','exp(x)-exp(-x)-2*x','x-sin(x)'),raw('53',P0,r'\left(\frac1x-\frac1{e^x-1}\right)',0,'+','1/2','exp(x)-1-x','x*(exp(x)-1)',pre=[('Make one fraction',f'The form is {m(r"\infty-\infty")}. Common bottom: {m(r"\dfrac{e^x-1-x}{x(e^x-1)}")}.')]))
two(4,raw('31',Z,r'\frac{\arcsin x}{x}',0,'+','1','asin(x)','x'),raw('44',IN,r'\sqrt x\,e^{-x/2}',oo,'-','0','sqrt(x)','exp(x/2)',pre=[('Turn the product into a quotient',f'The form is {m(r"\infty\cdot 0")}. Write {m(r"\dfrac{\sqrt x}{e^{x/2}}")}.')]))
# ---------------------------------------------------------------- Newton 3.8 (p. 276)
def shown(v,d):
    """A number as you would write it: d decimals, or as given (d=0)."""
    return f'{float(v):.{d}f}' if d else f'{float(v):.6g}'
def small(v):
    """Very small values as 9.78 * 10^-6, never as 9.78e-06."""
    v=float(v)
    if v and abs(v)<1e-3:
        a,e=f'{v:.2e}'.split('e'); return r'%s\cdot10^{%d}'%(a,int(e))
    return f'{v:.6g}'
def newt(f,x1,k):
    f=E(f); g=diff(f,x); X=[Float(x1,30)]
    for _ in range(k): X.append(X[-1]-f.subs(x,X[-1]).evalf(30)/g.subs(x,X[-1]).evalf(30))
    return f,g,X
def NEW(no,text,f,x1,k,dp,mock=0,basic=0,lab=None,extra=None,**o):
    """k = steps; asks x_{k+1} (or the root)"""
    F,G,X=newt(f,x1,k); v=f'{float(X[k]):.{dp}f}'
    st=[('Write f and f′',f'{m("f(x)="+tx(F))} and {m(r"f\,'(x)="+tx(G))}.'),('Set up the step',D(r'x_{n+1}=x_n-\frac{f(x_n)}{f\,^{\prime}(x_n)}=x_n-\frac{%s}{%s}'%(tx(F).replace('x','x_n').replace('e^{x_n}','e^{x_n}'),tx(G).replace('x','x_n'))) if not F.has(sin,cos,exp,sqrt) else D(r'x_{n+1}=x_n-\frac{f(x_n)}{f\,^{\prime}(x_n)}'))]
    for i in range(1,k+1): st.append((f'Step {i}',f'{m("x_{%d}\\approx %s-\\dfrac{%s}{%s}\\approx %s"%(i+1,shown(X[i-1],max(dp,4) if i>1 else 0),small(F.subs(x,X[i-1])),small(G.subs(x,X[i-1])),shown(X[i],max(dp,4))))}'))
    if lab: 
        rt=nsolve(F,x,float(X[k]),prec=30)
        if abs(rt-X[k])>.5*10**-dp: BAD.append(('newton not converged',no,rt,X[k]))
        st.append(('Stop when nothing changes',f'The first {dp} decimals stay the same, so the root is about {m(v)}.')); part=R(v,rt,lab,dp=dp)
    else: part=R(v,X[k],'x_{%d}\\approx'%(k+1),dp=dp)
    ask(('m%d-2'%mock if mock else '3.8-'+no),NW,f'{K}3.8, no. {no} (p. 276)',text,st,(extra or [])+[part],mock=mock,basic=basic,trap='Keep all digits in the calculator between the steps. Round only the last value.',**o)
def eqn(q,x1,which): return f'Use Newton\'s method on {m(q)} with {m("x_1=%s"%x1)}. Find {m("x_%d"%which)} (four decimal places).'
NEW('6',eqn('2x^3-3x^2+2=0',-1,3),'2*x**3-3*x**2+2',-1,2,4,basic=1)
NEW('8',eqn('x^7+4=0',-1,3),'x**7+4',-1,2,4,basic=1)
NEW('9',eqn('x^3+x+3=0',-1,2),'x**3+x+3',-1,1,4,basic=1)
NEW('12',f'Use Newton\'s method to find {m(r"\sqrt[8]{500}")} to six decimal places. Start at {m("x_1=2")}.','x**8-500',2,5,6,lab=r'\sqrt[8]{500}\approx')
NEW('15',f'Find the positive root of {m(r"\sin x=x^2")} to six decimal places. Start at {m("x_1=1")}.','sin(x)-x**2',1,4,6,lab=r'x\approx')
NEW('16',f'Find the positive root of {m(r"3\sin x=x")} to six decimal places. Start at {m("x_1=2")}.','3*sin(x)-x',2,4,6,lab=r'x\approx')
NEW('21',f'Solve {m(r"x^3=\cos x")} to six decimal places. Start at {m("x_1=1")}.','x**3-cos(x)',1,4,6,lab=r'x\approx')
NEW('30a',f'Solve {m("x^3-x=1")} to six decimal places. Start at {m("x_1=1")}.','x**3-x-1',1,5,6,lab=r'x\approx')
ask('3.8-29',NW,K+'3.8, no. 29 (p. 277)',f'Newton\'s method on {m("x^3-3x+6=0")} fails for {m("x_1=1")}. Which value makes it fail?',[('Differentiate',m('f\\,\'(x)=3x^2-3')+'.'),('Put in the start value',f'{m("f\\,'(1)=0")}. You would divide by 0: the tangent is flat and never meets the x-axis.')],[V('0','3*1-3',"f\\,'(1) =")],trap='A flat tangent is the standard reason for a failure.')
def root_ab(f,a_,b_): 
    F=E(f); fa,fb=F.subs(x,a_),F.subs(x,b_); assert fa*fb<0; return fa,fb
def NEWM(mk,no,q,f,a_,b_,x1,k,dp):
    fa,fb=root_ab(f,a_,b_); ex=[V(str(fa),fa,f'(a)\\; f({a_})=',tex=tx(fa)) if fa.is_rational else R(f'{float(fa):.3f}',fa,f'(a)\\; f({a_})\\approx',dp=3),V(str(fb),fb,f'f({b_})=',tex=tx(fb)) if fb.is_rational else R(f'{float(fb):.3f}',fb,f'f({b_})\\approx',dp=3)]
    NEW(no,f'Let {m("f(x)="+q)}. (a) Work out {m(f"f({a_})")} and {m(f"f({b_})")} and say why {m("f")} has a root between {m(str(a_))} and {m(str(b_))}. (b) Use Newton\'s method from {m(f"x_1={x1}")} to find that root to {dp} decimal places.',f,x1,k,dp,mock=mk,lab=r'(b)\; x\approx',extra=ex)
    Q[-1]['steps'].insert(0,('(a) Change of sign',f'{m(f"f({a_})={tx(fa) if fa.is_rational else f"{float(fa):.3f}"}")} and {m(f"f({b_})={tx(fb) if fb.is_rational else f"{float(fb):.3f}"}")} have different signs and {m("f")} is continuous, so there is a root in between (Intermediate Value Theorem).'))
NEWM(1,'13','3x^4-8x^3+2','3*x**4-8*x**3+2',2,3,3,5,6)
NEWM(2,'10','x^4-x-1','x**4-x-1',1,2,1,6,6)
NEWM(3,'17',r'3\cos x-x-1','3*cos(x)-x-1',0,1,1,4,6)
NEWM(4,'20',r'(x-1)^2-\sqrt x','(x-1)**2-sqrt(x)',2,3,2,5,6)
# ---------------------------------------------------------------- absolute max/min 3.1 (p. 212)
def MAX(no,ftex,f,lo,hi,crit,mx,mn,mock=0,basic=0,var='x',fp=None,sing=(),**o):
    F=E(f); G=simplify(diff(F,x)); C=[E(z) for z in crit]; lo,hi=E(lo),E(hi)
    for z in C:
        if z not in [E(q) for q in sing] and abs(N(G.subs(x,z)))>1e-9: BAD.append((no,'not critical',z))
    pts=[lo]+C+[hi]; vals=[F.subs(x,z) for z in pts]; big=max(vals,key=lambda z:N(z)); sm=min(vals,key=lambda z:N(z))
    grid=[F.subs(x,lo+(hi-lo)*Rational(i,97)) for i in range(98)]; g=[float(re(N(z))) for z in grid]
    if max(g)>float(N(big))+1e-9 or min(g)<float(N(sm))-1e-9: BAD.append((no,'missed extreme'))
    st=[('Differentiate',D(r"f\,'(%s)=%s"%(var,(fp or tx(G)).replace('x',var) if not fp else fp))),
        ('Critical numbers inside',f'{m(r"f\,^{\prime}=0")}'+(' or undefined' if sing else '')+f' at {m(", ".join(var+"="+tx(z) for z in C))}.'),
        ('Compare the values','; '.join(m(f'f({tx(z)})={tx(simplify(v))}'+('' if simplify(v).is_rational else rf'\approx {float(N(v)):.3f}')) for z,v in zip(pts,vals))+'.'),
        ('Pick out',f'Largest: {M(simplify(big))}. Smallest: {M(simplify(sm))}.')]
    pr=[V(mx,big,r'\text{maximum} ='),V(mn,sm,r'\text{minimum} =')]; iv=m(f'[{tx(lo)},\\,{tx(hi)}]')
    ask(f'm{mock}-3' if mock else '3.1-'+no,MM,f'{K}3.1, no. {no} (p. 212)',f'Find the absolute maximum and minimum of {m(f"f({var})="+ftex)} on {iv}.',st,pr,mock=mock,basic=basic,trap="Don't forget the two end points, and leave out critical numbers outside the interval.",**o)
MAX('46','5+54x-2x^3','5+54*x-2*x**3',0,4,['3'],'113','5',basic=1)
MAX('47','2x^3-3x^2-12x+1','2*x**3-3*x**2-12*x+1',-2,3,['-1','2'],'8','-19',basic=1)
MAX('48','x^3-6x^2+5','x**3-6*x**2+5',-3,5,['0','4'],'5','-76',basic=1)
MAX('50','(t^2-4)^3','(x**2-4)**3',-2,3,['0','2'],'125','-64',var='t',fp='6t(t^2-4)^2')
MAX('52',r'\frac{x}{x^2-x+1}','x/(x**2-x+1)',0,3,['1'],'1','0')
MAX('54',r'\frac{\sqrt t}{1+t^2}','sqrt(x)/(1+x**2)',0,2,['1/sqrt(3)'],'3**Rational(3,4)/4','0',var='t',fp=r'\frac{1-3t^2}{2\sqrt t\,(1+t^2)^2}')
MAX('55',r'2\cos t+\sin 2t','2*cos(x)+sin(2*x)',0,'pi/2',['pi/6'],'3*sqrt(3)/2','0',var='t',fp=r'-2\sin t+2\cos 2t=-2(2\sin t-1)(\sin t+1)')
MAX('60','x^4-3x^3+3x^2-x','x**4-3*x**3+3*x**2-x',0,2,['1/4','1'],'2','-27/256')
MAX('49','3x^4-4x^3-12x^2+1','3*x**4-4*x**3-12*x**2+1',-2,3,['-1','0','2'],'33','-31',mock=1)
MAX('59','x^5-x^3+2','x**5-x**3+2',-1,1,['-sqrt(Rational(3,5))','0','sqrt(Rational(3,5))'],'2+6*sqrt(15)/125','2-6*sqrt(15)/125',mock=2)
MAX('62',r'x-2\cos x','x-2*cos(x)',-2,0,['-pi/6'],'-2-2*cos(2)','-pi/6-sqrt(3)',mock=3)
MAX('61',r'x\sqrt{x-x^2}','x*sqrt(x-x**2)',0,1,['3/4'],'3*sqrt(3)/16','0',mock=4,fp=r'\frac{3x-4x^2}{2\sqrt{x-x^2}}')
# ---------------------------------------------------------------- Mean Value Theorem 3.2 (p. 220)
def MVT(no,ftex,f,lo,hi,cs,rolle=False,mock=0,basic=0,hyp='It is continuous and differentiable there',bad=(),tail=None,**o):
    F=E(f); G=diff(F,x); lo,hi=E(lo),E(hi); sl=simplify((F.subs(x,hi)-F.subs(x,lo))/(hi-lo)); al=[z for z in solve(Eq(G,sl),x) if z.is_real and N(z)>N(lo) and N(z)<N(hi)]
    if rolle and sl!=0: BAD.append((no,'not rolle'))
    st=[('Check the conditions',hyp+(f', and {m(f"f({tx(lo)})=f({tx(hi)})={tx(simplify(F.subs(x,lo)))}")}.' if rolle else '.')),
        ('Slope you need','Rolle says '+m(r"f\,'(c)=0")+'.' if rolle else D(r"f\,'(c)=\frac{f(%s)-f(%s)}{%s-(%s)}=%s"%(tx(hi),tx(lo),tx(hi),tx(lo),tx(sl)))),
        ('Solve for c',f'{m(r"f\,^{\prime}(c)="+tx(G.subs(x,c))+"="+tx(sl))} gives {m("c="+", ".join(tx(z) for z in solve(Eq(G,sl),x)))}.'),('Keep c inside',f'Inside {m(f"({tx(lo)},{tx(hi)})")}: {m("c="+", ".join(tx(z) for z in al))}.')]
    th="Rolle's Theorem" if rolle else 'the Mean Value Theorem'; pr=[SET(cs,al,'c =' )]; qq=f'Check the conditions of {th} for {m("f(x)="+ftex)} on {m(f"[{tx(lo)},\\,{tx(hi)}]")}, then find every {m("c")} it promises.'
    if tail: qq='(a) '+qq+' (b) '+tail[0]; st=[('(a) '+i,j) for i,j in st]+[('(b) '+i,j) for i,j in tail[1]]; pr[0]['x']='(a)'; pr+=tail[2]
    ask(f'm{mock}-5' if mock else '3.2-'+no,MV,f'{K}3.2, no. {no} (p. 220)'.replace('no. ','no. ')+('' if not tail else f' and {tail[3]}'),qq,st,pr,mock=mock,basic=basic,trap='A solution outside the open interval doesn\'t count.',**o)
MVT('6','x^3-2x^2-4x+2','x**3-2*x**2-4*x+2',-2,2,['-2/3'],rolle=True,basic=1)
MVT('8',r'x+\frac1x','x+1/x','1/2',2,['1'],rolle=True,basic=1,hyp='The only problem is at 0, and 0 isn\'t in the interval')
MVT('12','x^3-3x+2','x**3-3*x+2',-2,2,['-2/sqrt(3)','2/sqrt(3)'],basic=1)
ask('3.2-9',MV,K+'3.2, no. 9 (p. 220)',f'{m("f(x)=1-x^{2/3}")} has {m("f(-1)=f(1)")}, but no {m("c")} in {m("(-1,1)")} with {m("f\\,'(c)=0")}. At which {m("x")} does a condition of Rolle\'s Theorem fail?',[('Differentiate',m(r"f\,'(x)=-\tfrac23x^{-1/3}")+', never 0.'),('Find the gap',f'{m("f\\,'(0)")} doesn\'t exist, so {m("f")} isn\'t differentiable on the whole of {m("(-1,1)")}.'),('Conclude','A condition is missing, so the theorem promises nothing. No contradiction.')],[V('0',None,'x =')],trap='A theorem can only be broken when all its conditions hold.')
ask('3.2-17',MV,K+'3.2, no. 17 (p. 220)',f'For {m("f(x)=(x-3)^{-2}")} there is no {m("c")} in {m("(1,4)")} with {m("f(4)-f(1)=f\\,'(c)(4-1)")}. Which {m("x")} in {m("[1,4]")} is the reason?',[('Look for the hole',f'{m("f(3)")} divides by 0.'),('Conclude',f'{m("f")} isn\'t continuous on {m("[1,4]")}, so the Mean Value Theorem can\'t be used.')],[V('3',None,'x =')],trap='Check the conditions before the calculation.')
ask('3.2-19',MV,K+'3.2, no. 19 (p. 220)',f'Show that {m("2x+\\cos x=0")} has exactly one real root.',[('At least one',f'{m("f(x)=2x+\\cos x")} is continuous, {m("f(-1)=-2+\\cos1<0")} and {m("f(0)=1>0")}. So there is a root between −1 and 0.'),('Not two',f'If there were two roots, Rolle would give a {m("c")} with {m("f\\,'(c)=0")}. But {m("f\\,'(x)=2-\\sin x\\ge1")}.'),('Conclude','Exactly one root.')],[],trap='Two halves: the Intermediate Value Theorem for "at least one", Rolle for "at most one".')
ask('3.2-34',MV,K+'3.2, no. 34 (p. 220)','A car shows 30 mi/h at 2:00 pm and 50 mi/h at 2:10 pm. Show that at some moment in between its acceleration is exactly 120 mi/h².',[('Set up',f'Let {m("v(t)")} be the speed, {m("t")} in hours. Ten minutes are {m("\\tfrac16")} h.'),('Mean Value Theorem',m("v'(c)=\\dfrac{50-30}{1/6}=120")+' for some moment c in between.')],[],trap='Change minutes into hours first.')
MVT('15',r'\sqrt x','sqrt(x)',0,4,['1'],mock=1,hyp='It is continuous on [0, 4] and differentiable on (0, 4)',tail=(f'{m("3\\le f\\,'(x)\\le 5")} for all {m("x")}. Between which two numbers must {m("f(8)-f(2)")} lie?',[('Mean Value Theorem',m("f(8)-f(2)=f\\,'(c)\\,(8-2)=6f\\,'(c)")+'.'),('Use the bounds',m("6\\cdot3\\le 6f\\,'(c)\\le 6\\cdot5")+'.')],[V('18','6*3',r'\text{smallest} =',x='(b)'),V('30','6*5',r'\text{largest} =')],'no. 26'))
MVT('16','x^3-2x','x**3-2*x',-2,2,['-2/sqrt(3)','2/sqrt(3)'],mock=2,tail=(f'Can a function have {m("f(0)=-1")}, {m("f(2)=4")} and {m("f\\,'(x)\\le2")} for all {m("x")}?',[('Needed slope',m("f\\,'(c)=\\dfrac{4-(-1)}{2-0}=\\dfrac52")+' for some c.'),('Compare',m('\\tfrac52>2')+', so no such function exists.')],[PICK(['Yes','No'],1,'(b)')],'no. 27'))
ask('m3-5',MV,K+'3.2, no. 18 (p. 220) and no. 20',f'(a) For {m("f(x)=2-|2x-1|")} on {m("[0,3]")}, work out {m("\\dfrac{f(3)-f(0)}{3-0}")}. No {m("c")} has {m("f\\,'(c)")} equal to it: at which {m("x")} does a condition of the Mean Value Theorem fail? (b) Show that {m("2x-1-\\sin x=0")} has exactly one real root. Write the proof on paper, then answer: what is the smallest value {m("f\\,'(x)=2-\\cos x")} can take?',[('(a) The slope',f'{m("f(0)=2-1=1")} and {m("f(3)=2-5=-3")}, so the slope is {m("\\dfrac{-3-1}{3}=-\\dfrac43")}.'),('(a) The derivative',f'{m("f\\,'(x)=2")} for {m("x<\\tfrac12")} and {m("-2")} for {m("x>\\tfrac12")}, never {m("-\\tfrac43")}.'),('(a) Find the gap',f'At {m("x=\\tfrac12")} the graph has a corner, so {m("f")} isn\'t differentiable on all of {m("(0,3)")}. A condition is missing, so the theorem promises nothing.'),('(b) At least one',f'{m("f(0)=-1<0")} and {m("f(\\pi)=2\\pi-1>0")}: a root in between.'),('(b) Not two',f'Two roots would give {m("f\\,'(c)=0")} (Rolle), but {m("f\\,'(x)=2-\\cos x\\ge1")}.')],[V('-4/3','((2-5)-(2-1))/Integer(3)','\\text{slope} =',x='(a)'),V('1/2','solve(2*x-1,x)[0]','x ='),V('1','2-1',"\\min f\\,' =",x='(b)')],mock=3,trap='Check the conditions first. A corner is enough to break them.')
MVT('14',r'\frac1x','1/x',1,3,['sqrt(3)'],mock=4,hyp='The only problem is at 0, and 0 isn\'t in the interval',tail=(f'For {m("f(x)=\\tan x")}, {m("f(0)=f(\\pi)")}, but no {m("c")} in {m("(0,\\pi)")} has {m("f\\,'(c)=0")}. At which {m("x")} does a condition of Rolle\'s Theorem fail?',[('Look for the gap',f'{m("\\tan x")} isn\'t defined at {m("\\pi/2")}, so it isn\'t continuous on {m("[0,\\pi]")}.')],[V('pi/2',None,'x =',x='(b)')],'no. 10'))
