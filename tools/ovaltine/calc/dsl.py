"""Helpers for the Calculus textbook questions. Every answer is typed by hand (val) AND computed from the question (chk).
A difference stops the build."""
from sympy import *
from sympy.parsing.sympy_parser import parse_expr
x,t,u,h,r,y,n,a,b,c,p,s,w=symbols('x t u h r y n a b c p s w',real=True); NS={k:v for k,v in globals().items()}
Q=[]; BAD=[]
def E(v): return parse_expr(v,local_dict=NS) if isinstance(v,str) else sympify(v)
def tx(e,ln=True):
    q=latex(E(e),ln_notation=True,inv_trig_style='full',fold_short_frac=False,mul_symbol=None); return q.replace(r'\sin{\left(x \right)}',r'\sin x').replace(r'\cos{\left(x \right)}',r'\cos x').replace(r'\ln{\left(x \right)}',r'\ln x').replace(r'\sin{\left(t \right)}',r'\sin t').replace(r'\cos{\left(t \right)}',r'\cos t').replace(r'\left(x \right)','x')
m=lambda q:r'\('+q+r'\)'; M=lambda e:m(tx(e)); D=lambda q:r'\['+q+r'\]'
def close(A,B,tol=1e-9):
    d=simplify(E(A)-E(B)); 
    if d==0: return True
    fs=sorted(d.free_symbols,key=str)
    try: return all(abs(complex(N(d.subs({f:v+.13*i for i,f in enumerate(fs)}))))<tol for v in (.31,.47,.83))
    except Exception: return False
def V(val,chk,l='',**o):
    """number or formula"""
    if chk is not None and not close(val,chk): BAD.append((o.get('id'),str(val),str(E(chk)),str(N(E(chk)))))
    d={'s':{'t':'x','v':o.pop('tex',None) or tx(val)}}; return fin(d,l,o)
def R(val,chk,l='',dp=4,tol=None,**o):
    """rounded decimal, val as a string"""
    q=float(N(E(chk))); 
    if abs(q-float(val))>.5*10**-dp+1e-12: BAD.append(('round',val,q))
    d={'s':{'t':'x','v':val,'dec':1,'tol':tol or 1.5*10**-dp}}; return fin(d,l,o)
def fin(d,l,o):
    if l: d['l']=l
    if o.get('x'): d['x']=o['x']
    if o.get('r'): d['r']=o['r']
    if o.get('u'): d['u']=o['u']
    return d
def SET(vals,chk,l='',**o):
    A=sorted(N(E(v)) for v in vals); B=sorted(N(E(v)) for v in chk)
    if len(A)!=len(B) or any(abs(i-j)>1e-9 for i,j in zip(A,B)): BAD.append(('set',vals,chk))
    return fin({'s':{'t':'set','v':r'\{'+', '.join(tx(v) for v in vals)+r'\}'}} if len(vals)>1 else {'s':{'t':'x','v':tx(vals[0])}},l,o)
def PICK(opts,v,words='',**o): return fin({'s':{'t':'pick','o':opts,'v':v}},o.get('l',''),{**o,'x':words})
def NONE(l,u='Divergent',**o): return fin({'s':{'t':'none'}},l,{**o,'u':u})
def ask(id,topic,src,q,steps,parts,mock=0,basic=0,trap='',t=None,hints=None,ans=None):
    """steps: [(what, how)]. mock 1-4: only in that mock test."""
    Q.append(dict(id='st-'+id,topic=topic,src=src,q=q,steps=steps,p=parts,mock=mock,basic=basic,trap=trap,t=t,hints=hints,ans=ans))
