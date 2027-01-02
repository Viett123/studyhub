"""Recalculates the answers of the "Final Exam Prep" questions from the question text (typed in here by hand), not from the deck's solution.
Used by prep.py. A number: the answer. V(ok): checked with a condition. HAND: read and reasoned by a person, with the reason."""
from sympy import *
x,t,u,h,k,n,y,p,c,a,b=symbols('x t u h k n y p c a b',real=True); I_=integrate; o=oo; P=symbols('P',positive=True)
L=lambda f,at,d='+-':limit(f,x,at,d) if at not in (oo,-oo) else limit(f,x,at)
def newton(f,x1,m):
    z=S(x1)
    for _ in range(m): z=z-f.subs(x,z)/diff(f,x).subs(x,z)
    return z
def absx(f,A,B,crit,w=max): return w([N(f.subs(x,v)) for v in [A,B]+crit])
def T(f,A,B,m): d=S(B-A)/m; return d/2*(f.subs(x,A)+f.subs(x,B)+2*sum(f.subs(x,A+i*d) for i in range(1,m)))
def M(f,A,B,m): d=S(B-A)/m; return d*sum(f.subs(x,A+(i+S(1)/2)*d) for i in range(m))
def mac(f,m,at=0): return series(f,x,at,m).removeO()
def mvt(f,A,B): return [s for s in solveset(diff(f,x)-(f.subs(x,B)-f.subs(x,A))/(B-A),x,Interval.open(A,B))]
def imp(f,A,B): return integrate(f,(x,A,B))
Q=Rational
def num():
    r={}
    r['01-01']=L((exp(3*x)-1-3*x)/x**2,0); r['01-02']=L((x**2+3*x+2)/(2*x+1),1); r['01-03']=L((atan(2*x)-2*x)/x**3,0); r['01-04']=L(log(x)**2/sqrt(x),oo); r['01-05']=L(sqrt(x)*log(x),0,'+'); r['01-06']=L(x*sin(3/x),oo)
    r['01-07']=L(1/(2*x)-1/(exp(2*x)-1),0); r['01-08']=L(sqrt(x**2+6*x)-x,oo); r['01-09']=L((1+4*x)**(3/x),0); r['01-10']=L((1-2/x)**(5*x),oo); r['01-11']=L(x**(2/log(x)),oo); r['01-12']=exp(L(x*log(sin(2*x)),0,'+'))
    r['01-13']=exp(L(log(exp(x)+2*x)/x,oo)); r['01-14']=L((exp(4*x)-1-4*x)/x**2,0); r['01-15']=L((1-cos(3*x))/x**2,0); g=4*(x-3)+7*(x-3)**2; r['01-16']=L((g.subs(x,3+2*x)+g.subs(x,3+5*x))/x,0); r['01-17']=L(sqrt(4*x**2+1)/x,oo)
    r['01-18']=L(sin(2*x**2)/(3*x**2),0); r['01-19']=L(x**2*exp(3*x),-oo); r['01-20']=L((5**x-2**x)/x,0); r['01-21']=L((cos(2*x)-1+2*x**2)/x**4,0); r['01-22']=log(9)/4
    r['02-01']=newton(x**3-3*x-1,2,1); r['02-03']=(newton(x**2-11,3,2),5e-5); r['02-05']=S(4)-Q(5,3); r['02-06']=newton(cos(x)-2*x,0,1); r['02-07']=newton(x**4+x-3,1,1); r['02-08']=newton(4*x**3-8,1,1); z=Q(1,10); z=z*(2-7*z); r['02-10']=(z*(2-7*z),5e-5); r['02-11']=newton(x**5-35,2,1); r['02-12']=S(5)+2-Q(2,4)
    r['03-01']=absx(x**3-6*x**2+9*x+2,0,5,[1,3]); r['03-03']=absx(x*log(x),exp(-2),E,[exp(-1)],min); r['03-04']=absx(x*sqrt(8-x**2),-1,sqrt(8),[2]); r['03-05']=absx(x/(x**2-x+9),0,9,[3]); r['03-06']=absx(x-2*sin(x),0,2*pi,[pi/3,5*pi/3]); r['03-07']=absx(x**2*exp(-x),-1,3,[0,2],min)
    f=x**3+a*x**2+b; s=solve([diff(f,x).subs(x,4),f.subs(x,4)+22],[a,b]); r['03-09']=s[b]; A_=P**2+128/P; r['03-13']=A_.subs(P,solve(diff(A_,P),P)[0]); r['03-15']=S(0)
    r['04-01']=4*pi*10**2*2; r['04-02']=S(60)/(2*pi*6); r['04-03']=3*25*Q(24,60); r['04-04']=S(20)*3/15; r['04-05']=S(4)*600/5; d=sqrt((100-10*t)**2+(20*t)**2); r['04-06']=diff(d,t).subs(t,4); r['04-07']=Q(5,3)*Q(3,2); r['04-08']=Q(30,25)*2
    r['04-09']=4/(pi*(Q(2)/2)**2); r['04-11']=12/(pi*4); w=2*Q(1,2); r['04-12']=3/(6*w); r['04-13']=sin(pi/6)**2*3/S(40); r['04-14']=S(200)/500*cos(pi/4)**2; r['04-15']=30*cos(pi/3)*Q(1,10); r['04-16']=Q(3,5)*10; r['04-17']=S(400)*15/120; R=S(1)/(Q(1,60)+Q(1,30)); r['04-18']=None
    r['04-19']=abs((2*5-8*2)/S(10)); r['04-20']=S(13)*2/12; r['04-21']=48*(2*pi/60-2*pi/720)/10; r['04-22']=(sqrt(1)*(120*40+60*60)/sqrt(120**2+60**2),5e-2)
    r['05-01']=mvt(x**3-5*x,0,3)[0]; r['05-02']=mvt(x+9/x,1,4)[0]; r['05-03']=solve(1/sqrt(2*x+1)-Q(1,2),x)[0]; r['05-04']=(exp(2)-1)/2; r['05-05']=([v for v in solve(3*x**2-14*x+10,x) if 0<v<2][0],5e-3); r['05-07']=S(5)+3*5; r['05-11']=S(7); r['05-12']=-log((1-exp(-2))/2)
    r['06-03']=(5+Q(2,10)-Q(4,1000),5e-5); r['06-04']=Q(-12,6); r['06-05']=S(42); r['06-07']=Poly(mac(x**2*cos(3*x),8),x).coeff_monomial(x**6); r['06-08']=-factorial(9)/6; r['06-11']=cos(pi/3); r['06-12']=exp(-log(3)); r['06-13']=log(1+Q(1,2)); r['06-16']=Q(1,2)-Q(1,2)**5/10; r['06-17']=Q(1,7)/2/2**7; r['06-18']=Q(2,6)*Q(3,10)**3; r['06-19']=L((sin(x)-x+x**3/6)/x**5,0)
    r['07-01']=I_(6*x**2-4*x+1,(x,1,3)); r['07-02']=I_((3*x-2)/sqrt(x),(x,1,4)); r['07-03']=I_(x+5/x,(x,1,E)); r['07-04']=I_(4*cos(x)-6*sin(x),(x,0,pi/6)); r['07-05']=1/cos(pi/3)-1; r['07-06']=6*asin(Q(1,2)); r['07-07']=I_(2-x,(x,0,2))+I_(x-2,(x,2,5)); r['07-08']=I_(3*x**2,(x,0,2))+I_(10-x,(x,2,6)); r['07-09']=S(2)*13+3; r['07-10']=S(6)
    v=3*x**2-12*x+9; r['07-11']=I_(v,(x,0,1))-I_(v,(x,1,3)); r['07-12']=20+I_(12-Q(3,5)*x**2,(x,0,3)); r['07-13']=I_(x*exp(x**2),(x,0,2)); r['07-15']=sqrt(S(8)+1); r['07-20']=S(8); r['07-22']=I_(sqrt(1+x),(x,0,3))
    r['08-01']=M(x**2,0,8,4); r['08-02']=T(x**3+1,0,2,4); r['08-03']=Q(3,2)*(0+2*(8+14+18)+20); r['08-04']=S(4)*(9+10+6); r['08-05']=Q(2,2)*10+Q(3,2)*16+Q(5,2)*18; r['08-08']=sqrt(S(12)/(12*Q(4,10000))); r['08-09']=S(8)/(24*100); r['08-10']=Q(8,100)/16; r['08-11']=(Q(142,10)+Q(178,10))/2; r['08-12']=M(sin(x),0,pi,2)
    r['09-01']=imp(6/x**4,1,o); r['09-04']=imp(8*exp(-4*x),0,o); r['09-05']=imp(exp(2*x),-o,1); r['09-06']=imp(2/(x**2+9),-o,o); r['09-08']=imp(x*exp(-2*x),0,o); r['09-09']=I_(1/u**3,(u,1,o)); r['09-11']=imp(x/(x**2+4)**2,0,o); r['09-13']=limit(log((x+1)/(x+2)),x,oo)-log(Q(1,2)); r['09-14']=imp(4/(x+1)**3,1,o); r['09-15']=1/imp(exp(-x/5),0,o); r['09-16']=imp(40*exp(-x/5),0,o); r['09-17']=pi/2-atan(1)
    r['10-01']=I_(4*x-x**2,(x,0,4)); r['10-02']=I_(12-3*x**2,(x,-2,2)); r['10-03']=I_(y+6-y**2,(y,-2,3)); r['10-04']=2*I_(4*x-x**3,(x,0,2)); g=cos(x)-sqrt(3)*sin(x); r['10-05']=I_(g,(x,0,pi/6))-I_(g,(x,pi/6,pi/2)); r['10-06']=I_(exp(x)-x+1,(x,0,2)); r['10-07']=I_(6-y-y**2,(y,0,2)); r['10-10']=pi*I_(x+1,(x,0,4)); r['10-11']=pi*I_(9*x**2-x**4,(x,0,3)); r['10-12']=pi*I_(y**Q(2,3),(y,0,27)); r['10-13']=pi*I_((4-x**2)**2,(x,-2,2))
    r['10-15']=pi*I_((sqrt(y)+1)**2-(y/2+1)**2,(y,0,4)); r['10-16']=pi*tan(pi/3); r['10-17']=pi*imp(4/x**2,1,o); r['10-18']=I_((4-x**2)**2,(x,-2,2)); r['10-19']=pi/8*I_(x,(x,0,8)); r['10-20']=sqrt(3)*I_(9-x**2,(x,-3,3)); r['10-21']=I_((4-2*y)**2,(y,0,2)); r['10-23']=pi*I_(25-x**2,(x,3,5)); r['10-25']=2*pi*I_(16-x**2,(x,0,4))
    del r['04-18']; return r
def raw(tex):
    """value of a TeX answer"""
    s=tex
    for z in (r'\displaystyle',r'\left',r'\right',r'\,',r'\ ',r'\(',r'\)'): s=s.replace(z,'')
    s=re.sub(r'\\mathrm\{.*?\}(/\w+)?','',s); s=s.replace(r'\dfrac',r'\frac').replace(r'\tfrac',r'\frac')
    def grp(s,i):
        if s[i]=='{':
            d=1;j=i+1
            while d: d+=(s[j]=='{')-(s[j]=='}'); j+=1
            return s[i+1:j-1],j
        if s[i]=='\\': j=re.match(r'\\[a-z]+',s[i:]).end()+i; return s[i:j],j
        return s[i],i+1
    while '\\frac' in s:
        i=s.rindex('\\frac'); A,j=grp(s,i+5); B,j=grp(s,j); s=s[:i]+f'(({A})/({B}))'+s[j:]
    while '\\sqrt' in s:
        i=s.rindex('\\sqrt'); A,j=grp(s,i+5); s=s[:i]+f' sqrt({A})'+s[j:]
    s=re.sub(r'\\ln\s*(\(\(.*?\)/\(.*?\)\)|\d+)',r' log(\1)',s); s=s.replace(r'\pi',' pi ').replace('^{','**(').replace('}',')').replace('^','**').replace('{','(')
    s=re.sub(r'\be\b','E',s); s=re.sub(r'\be(?=\*\*)','E',s)
    from sympy.parsing.sympy_parser import parse_expr,standard_transformations as st,implicit_multiplication_application as im
    return parse_expr(s.strip(),transformations=st+(im,))
import re
# Checked by hand on 2 Jan 2027, pictures included: formulas, true statements and directions ("increasing", "decreasing").
HAND='02-02 02-04 02-09 02-13 03-02 03-08 03-10 03-11 03-12 03-14 04-10 04-18 05-06 05-08 05-09 05-10 05-13 06-01 06-02 06-06 06-09 06-10 06-14 06-15 06-20 06-21 06-22 06-23 07-14 07-16 07-17 07-18 07-19 07-21 08-06 08-07 08-13 09-02 09-03 09-07 09-10 09-12 10-08 10-09 10-14 10-22 10-24'.split()
def check(C):
    R=num(); bad=[]
    for z in C:
        i=z['id']
        if i in HAND: continue
        o=z['o'][z['v']]; m=re.findall(r'\\\((.*?)\\\)',o.replace('n=','')); e,tol=R[i] if isinstance(R[i],tuple) else (R[i],1e-9)
        if len(m)!=1 or abs(complex(N(raw(m[0])))-complex(N(e)))>tol: bad.append((i,o,str(e)))
    return len(R),bad
