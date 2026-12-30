from dsl import *
from bank1 import RR,TS,K
FT,DF,NI,IM,AR,VO='Derivative of an integral','Definite integrals','Numerical integration','Improper integrals','Area between curves','Volumes with discs and washers'
# ---------------------------------------------------------------- related rates 2.8 (p. 186-187), stories in our own words
def REL(no,pg,q,st,parts,mock=0,basic=0,trap='Put the numbers in after you differentiate, never before.'): ask(f'm{mock}-4' if mock else '2.8-'+no,RR,f'{K}2.8, no. {no} (p. {pg})',q,st,parts,mock=mock,basic=basic,trap=trap)
REL('14',186,'A snowball melts so that its surface area shrinks by 1 cm² per minute. How fast does the diameter shrink when it is 10 cm?',[('Link',m('S=\\pi D^2')+' with diameter D.'),('Differentiate',m('\\dfrac{dS}{dt}=2\\pi D\\,\\dfrac{dD}{dt}')+'.'),('Put in',m('-1=20\\pi\\,\\dfrac{dD}{dt}')+', so the diameter shrinks at '+m('\\dfrac1{20\\pi}\\approx0.016')+' cm/min.')],[V('1/(20*pi)','1/(2*pi*10)',x='It shrinks at',r='cm/min')],basic=1)
REL('15',186,'A lamp hangs 15 ft above the street. A man 6 ft tall walks away from the pole at 5 ft/s. How fast does the tip of his shadow move when he is 40 ft from the pole?',[('Name things','x = distance of the man, y = distance of the shadow tip, both from the pole.'),('Similar triangles',m('\\dfrac{15}{y}=\\dfrac{6}{y-x}')+', so '+m('9y=15x')+' and '+m('y=\\tfrac53x')+'.'),('Differentiate',m('\\dfrac{dy}{dt}=\\tfrac53\\cdot5=\\tfrac{25}3')+' ft/s. The 40 ft is not needed.')],[V('25/3','Rational(15,15-6)*5',r='ft/s')],trap='The tip is measured from the pole, not from the man.')
REL('18',186,'A spotlight on the ground shines on a wall 12 m away. A man 2 m tall walks from the light toward the wall at 1.6 m/s. How fast does his shadow on the wall shrink when he is 4 m from the wall?',[('Name things','x = distance from the light, y = height of the shadow.'),('Similar triangles',m('\\dfrac{y}{12}=\\dfrac2x')+', so '+m('y=\\dfrac{24}x')+'.'),('Differentiate',m('\\dfrac{dy}{dt}=-\\dfrac{24}{x^2}\\,\\dfrac{dx}{dt}')+'.'),('Put in','4 m from the wall means '+m('x=8')+': '+m('-\\tfrac{24}{64}\\cdot1.6=-0.6')+' m/s.')],[V('3/5','24/Integer(8)**2*Rational(8,5)',x='It shrinks at',r='m/s')],trap='x is measured from the light, so x = 12 − 4 = 8.')
REL('21',186,'The height of a triangle grows by 1 cm/min and its area by 2 cm²/min. How fast does the base change when the height is 10 cm and the area is 100 cm²?',[('Link',m('A=\\tfrac12bh')+'. Now '+m('100=\\tfrac12b\\cdot10')+', so '+m('b=20')+'.'),('Differentiate',m('\\dfrac{dA}{dt}=\\tfrac12\\left(b\\,\\dfrac{dh}{dt}+h\\,\\dfrac{db}{dt}\\right)')+' (product rule).'),('Put in',m('2=\\tfrac12(20\\cdot1+10\\,\\dfrac{db}{dt})')+', so '+m('\\dfrac{db}{dt}=-1.6')+' cm/min.')],[V('-8/5','(2*2-20*1)/Integer(10)',r'\dfrac{db}{dt} =',r='cm/min')],trap='Both b and h change, so you need the product rule.')
REL('23',186,'At noon ship A is 100 km west of ship B. A sails south at 35 km/h and B sails north at 25 km/h. How fast does the distance between them change at 4:00 pm?',[('Link','North to south they are '+m('60t')+' km apart after t hours, so '+m('z^2=100^2+(60t)^2')+'.'),('At 4 pm',m('60\\cdot4=240')+', so '+m('z=\\sqrt{100^2+240^2}=260')+'.'),('Differentiate',m('2z\\,z\'=2(60t)\\cdot60')+', so '+m("z'=\\dfrac{240\\cdot60}{260}=\\dfrac{720}{13}\\approx55.4")+' km/h.')],[V('720/13','diff(sqrt(10000+3600*t**2),t).subs(t,4)',r='km/h')])
REL('29',186,'Gravel falls at 30 ft³/min onto a cone-shaped pile whose base diameter always equals its height. How fast does the height grow when the pile is 10 ft high?',[('One variable',m('r=\\tfrac h2')+', so '+m('V=\\tfrac13\\pi r^2h=\\tfrac{\\pi}{12}h^3')+'.'),('Differentiate',m('\\dfrac{dV}{dt}=\\tfrac{\\pi}4h^2\\,\\dfrac{dh}{dt}')+'.'),('Put in',m('30=25\\pi\\,\\dfrac{dh}{dt}')+', so '+m('\\dfrac{dh}{dt}=\\dfrac6{5\\pi}\\approx0.38')+' ft/min.')],[V('6/(5*pi)','30/diff(pi*h**3/12,h).subs(h,10)',r='ft/min')],trap='Remove r first. Otherwise you have two unknown rates.')
REL('31',187,'The sides of an equilateral triangle grow by 10 cm/min. How fast does the area grow when the sides are 30 cm?',[('Link',m('A=\\tfrac{\\sqrt3}4s^2')+'.'),('Differentiate',m('\\dfrac{dA}{dt}=\\tfrac{\\sqrt3}2s\\,\\dfrac{ds}{dt}')+'.'),('Put in',m('\\tfrac{\\sqrt3}2\\cdot30\\cdot10=150\\sqrt3\\approx259.8')+' cm²/min.')],[V('150*sqrt(3)','diff(sqrt(3)/4*s**2,s).subs(s,30)*10',r='cm²/min')],basic=1)
REL('33',187,'A ladder slides down a wall. Its top falls at 0.15 m/s. When the bottom is 3 m from the wall, the bottom moves away at 0.2 m/s. How long is the ladder?',[('Link',m('x^2+y^2=L^2')+', L is constant.'),('Differentiate',m("2x\\,x'+2y\\,y'=0")+'.'),('Put in',m('3\\cdot0.2-0.15y=0')+', so '+m('y=4')+'.'),('Length',m('L=\\sqrt{3^2+4^2}=5')+' m.')],[V('5','sqrt(9+(3*Rational(1,5)/Rational(3,20))**2)','L =',r='m')],trap='The top moves down, so its rate is −0.15.')
REL('39',187,f'Two resistors in parallel: {m("\\dfrac1R=\\dfrac1{R_1}+\\dfrac1{R_2}")}. {m("R_1")} grows by 0.3 Ω/s and {m("R_2")} by 0.2 Ω/s. How fast does {m("R")} change when {m("R_1=80")} Ω and {m("R_2=100")} Ω?',[('R now',m('\\dfrac1R=\\dfrac1{80}+\\dfrac1{100}=\\dfrac9{400}')+', so '+m('R=\\dfrac{400}9')+'.'),('Differentiate',m("-\\dfrac{R'}{R^2}=-\\dfrac{R_1'}{R_1^2}-\\dfrac{R_2'}{R_2^2}")+'.'),('Put in',m("R'=\\left(\\tfrac{400}9\\right)^2\\left(\\tfrac{0.3}{6400}+\\tfrac{0.2}{10000}\\right)=\\tfrac{107}{810}\\approx0.132")+' Ω/s.')],[V('107/810','diff(1/(1/(80+Rational(3,10)*t)+1/(100+Rational(1,5)*t)),t).subs(t,0)',"R' =",r='Ω/s')])
REL('17',186,'(a) Two cars leave the same point, one south at 60 mi/h, one west at 25 mi/h. How fast does the distance between them grow two hours later? (b) A gas follows PV = C. Its volume is 600 cm³, its pressure 150 kPa, and the pressure grows by 20 kPa/min. How fast does the volume shrink?',[('(a) Link',m('z^2=x^2+y^2')+'. After 2 h: '+m('x=50,\\ y=120,\\ z=130')+'.'),('(a) Differentiate',m("z\\,z'=x\\,x'+y\\,y'")+', so '+m("z'=\\dfrac{50\\cdot25+120\\cdot60}{130}=65")+' mi/h.'),('(b) Product rule',m("P'V+PV'=0")+'.'),('(b) Put in',m("20\\cdot600+150V'=0")+', so '+m("V'=-80")+' cm³/min.')],[V('65','diff(sqrt((60*t)**2+(25*t)**2),t).subs(t,2)',x='(a)',r='mi/h'),V('80','20*600/Integer(150)',x='(b) It shrinks at',r='cm³/min')],mock=1)
Q[-1]['src']=K+'2.8, no. 17 (p. 186) and 37 (p. 187)'
REL('25',186,'Water leaks out of a cone-shaped tank (point down) at 10 000 cm³/min while water is pumped in at a constant rate. The tank is 6 m high and 4 m wide at the top. The level rises by 20 cm/min when the water is 2 m deep. How fast is water pumped in?',[('One variable','Radius to height is '+m('200:600')+', so '+m('r=\\tfrac h3')+' and '+m('V=\\tfrac{\\pi}{27}h^3')+'.'),('Differentiate',m('\\dfrac{dV}{dt}=\\tfrac{\\pi}9h^2\\,\\dfrac{dh}{dt}=\\tfrac{\\pi}9\\cdot200^2\\cdot20=\\tfrac{800000\\pi}9')+'.'),('In minus out',m('\\text{in}=10000+\\tfrac{800000\\pi}9\\approx289\\,253')+' cm³/min.')],[V('10000+800000*pi/9','10000+diff(pi*h**3/27,h).subs(h,200)*20',x='Pumped in:',r='cm³/min')],mock=2,trap='Use centimetres everywhere. And the change is in minus out.')
REL('43',187,'A camera stands 4000 ft from a launch pad. A rocket rises straight up. When it is 3000 ft high its speed is 600 ft/s. (a) How fast does the distance from the camera to the rocket change? (b) How fast does the camera\'s angle of elevation change?',[('(a) Link',m('z^2=4000^2+y^2')+', now '+m('z=5000')+'.'),('(a) Differentiate',m("z'=\\dfrac{y\\,y'}z=\\dfrac{3000\\cdot600}{5000}=360")+' ft/s.'),('(b) Link',m('\\tan\\theta=\\dfrac y{4000}')+'.'),('(b) Differentiate',m("\\sec^2\\theta\\;\\theta'=\\dfrac{y'}{4000}")+' with '+m('\\cos\\theta=\\tfrac45')+': '+m("\\theta'=\\tfrac{16}{25}\\cdot\\tfrac{600}{4000}=0.096")+' rad/s.')],[V('360','diff(sqrt(16000000+y**2),y).subs(y,3000)*600',x='(a)',r='ft/s'),V('12/125','diff(atan(y/4000),y).subs(y,3000)*600',x='(b)',r='rad/s')],mock=3)
REL('22',186,'A boat is pulled to a dock by a rope that runs over a pulley 1 m higher than the bow. (a) The rope is pulled in at 1 m/s. How fast does the boat approach when it is 8 m from the dock? (b) A kite flies 100 ft high and moves horizontally away at 8 ft/s. How fast does the angle between string and horizontal shrink when 200 ft of string is out?',[('(a) Link',m('z^2=x^2+1')+', now '+m('z=\\sqrt{65}')+'.'),('(a) Differentiate',m("x\\,x'=z\\,z'")+', so '+m("x'=-\\dfrac{\\sqrt{65}}8\\approx-1.01")+' m/s.'),('(b) Link',m('\\cot\\theta=\\dfrac x{100}')+' and '+m('\\sin\\theta=\\tfrac{100}{200}=\\tfrac12')+'.'),('(b) Differentiate',m("-\\csc^2\\theta\\;\\theta'=\\dfrac8{100}")+', so '+m("\\theta'=-\\tfrac14\\cdot\\tfrac8{100}=-0.02")+' rad/s.')],[V('sqrt(65)/8','sqrt(65)/8',x='(a)',r='m/s'),V('1/50','-diff(atan(100/x),x).subs(x,100*sqrt(3))*8',x='(b) It shrinks at',r='rad/s')],mock=4)
Q[-1]['src']=K+'2.8, no. 22 (p. 186) and 30 (p. 187)'
# ---------------------------------------------------------------- Taylor 11.10 (p. 811-812)
def TAY(no,ftex,f,a0,terms,val,via=None,rad=None,mock=0,basic=0,q=None,trap='Divide by n!. That factor is what people forget most.',ret=0,l='T(x)=',pg=811):
    F=E(f); a0=E(a0); dv=[F]; 
    for _ in range(12): dv.append(diff(dv[-1],x))
    co=[simplify(limit(g_,x,a0)/factorial(i)) for i,g_ in enumerate(dv)]; nz=[i for i,z in enumerate(co) if z!=0][:terms]; P=sum(co[i]*(x-a0)**i for i in nz)
    c_='x' if a0==0 else '(x-%s)'%tx(a0) if a0>0 else '(x+%s)'%tx(-a0)
    if via: st=via
    else: st=[('Derivatives at the centre',', '.join(m(('f' if i==0 else "f"+"'"*i if i<4 else 'f^{(%d)}'%i)+'(%s)=%s'%(tx(a0),tx(co[i]*factorial(i)))) for i in range(nz[-1]+1))+'.'),('Put them into the formula',D(r'T(x)=\sum\frac{f^{(n)}(a)}{n!}(x-a)^n'))]
    st=st+[('Result',D(''.join(('' if k==0 and co[i]>0 else '+' if co[i]>0 else '-')+('' if abs(co[i])==1 and i>0 else tx(abs(co[i])))+('' if i==0 else c_ if i==1 else c_+'^{%d}'%i) for k,i in enumerate(nz))+r'+\cdots'))]
    tex=''.join(('' if k==0 and co[i]>0 else '+' if co[i]>0 else '-')+('' if abs(co[i])==1 and i>0 else tx(abs(co[i])))+('' if i==0 else c_ if i==1 else c_+'^{%d}'%i) for k,i in enumerate(nz)); pr=[V(val,P,l,tex=tex)]
    if rad: st.append(('Radius of convergence',rad[1])); pr.append(PICK(rad[2],rad[0],'Radius of convergence'))
    if ret: return st,pr
    word=['','','two','three','four','five'][terms]
    ask(f'm{mock}-6' if mock else '11.10-'+no,TS,f'{K}11.10, no. {no} (p. {pg})',q or f'Find the first {word} nonzero terms of the {"Maclaurin series" if a0==0 else "Taylor series"} of {m("f(x)="+ftex)}'+('' if a0==0 else f' at {m("a="+tx(a0))}')+('.' if not rad else ', and its radius of convergence.'),st,pr,mock=mock,basic=basic,trap=trap)
RO=['1','2','Infinite']; inf=lambda why:(2,why,RO)
TAY('5','xe^x','x*exp(x)',0,4,'x+x**2+x**3/2+x**4/6',basic=1)
TAY('7',r'\sqrt[3]{x}','x**Rational(1,3)',8,4,'2+(x-8)/12-(x-8)**2/288+5*(x-8)**3/20736')
TAY('8',r'\ln x','ln(x)',1,4,'(x-1)-(x-1)**2/2+(x-1)**3/3-(x-1)**4/4',basic=1)
TAY('9',r'\sin x','sin(x)','pi/6',4,'1/2+sqrt(3)/2*(x-pi/6)-(x-pi/6)**2/4-sqrt(3)/12*(x-pi/6)**3')
TAY('13',r'\cos x','cos(x)',0,3,'1-x**2/2+x**4/24',basic=1,rad=inf('The factorials grow faster than any power, so the ratio test gives 0 for every x: the radius is infinite.'))
TAY('14','e^{-2x}','exp(-2*x)',0,4,'1-2*x+2*x**2-4*x**3/3',basic=1,rad=inf('The ratio '+m('\\left|\\tfrac{2x}{n+1}\\right|\\to0')+' for every x: the radius is infinite.'))
TAY('15','2^x','2**x',0,3,'1+x*ln(2)+x**2*ln(2)**2/2',via=[('Rewrite',m('2^x=e^{x\\ln2}')+'.'),('Use the known series',m('e^u=1+u+\\tfrac{u^2}{2!}+\\cdots')+' with '+m('u=x\\ln2')+'.')])
TAY('19','x^5+2x^3+x','x**5+2*x**3+x',2,3,'50+105*(x-2)+92*(x-2)**2',q=f'Find the first three terms (constant, {m("(x-2)")} and {m("(x-2)^2")}) of the Taylor series of {m("f(x)=x^5+2x^3+x")} at {m("a=2")}.')
TAY('21',r'\ln x','ln(x)',2,3,'ln(2)+(x-2)/2-(x-2)**2/8')
TAY('25',r'\sin x','sin(x)','pi',2,'-(x-pi)+(x-pi)**3/6')
TAY('26',r'\sqrt x','sqrt(x)',16,3,'4+(x-16)/8-(x-16)**2/512')
sub=lambda base,with_,after='':[('Start from a known series',m(base)+'.'),('Put in',m(with_)+after+'.')]
C_=r'\cos u=1-\tfrac{u^2}{2!}+\tfrac{u^4}{4!}-\cdots'
TAY('35',r'\arctan(x^2)','atan(x**2)',0,3,'x**2-x**6/3+x**10/5',via=sub(r'\arctan u=u-\tfrac{u^3}3+\tfrac{u^5}5-\cdots','u=x^2'),trap='Substitute into the known series. Ten derivatives by hand would take the whole exam.')
TAY('37',r'x\cos 2x','x*cos(2*x)',0,3,'x-2*x**3+2*x**5/3',via=sub(C_,'u=2x',', then multiply every term by x'),trap='Every power of 2x includes the 2: (2x)² = 4x².')
TAY('45',r'\cos(x^2)','cos(x**2)',0,3,'1-x**4/2+x**8/24',via=sub(C_,'u=x^2'),trap='(x²)² = x⁴, not x².')
def SUM(no,ftex,val,chk,why,mock=0,basic=0): ask('11.10-'+no,TS,f'{K}11.10, no. {no} (p. 812)',f'Find the sum of the series. {D(ftex)}',[('Compare with a known series',why[0]),('Read off x',why[1]),('Sum',M(val)+'.')],[V(val,chk,r'\text{sum} =')],basic=basic,trap='Match the powers and factorials first, then look for x.')
SUM('73',r'\sum_{n=0}^{\infty}(-1)^n\frac{x^{4n}}{n!}','exp(-x**4)',None,(m('e^u=\\sum\\dfrac{u^n}{n!}')+'.',m('(-1)^nx^{4n}=(-x^4)^n')+', so '+m('u=-x^4')+'.'))
SUM('75',r'\sum_{n=1}^{\infty}(-1)^{n-1}\frac{3^n}{n\,5^n}','ln(Rational(8,5))',sum((-1)**(k-1)*Rational(3,5)**k/k for k in range(1,60)),(m('\\ln(1+u)=\\sum(-1)^{n-1}\\dfrac{u^n}n')+'.',m('u=\\tfrac35')+', so '+m('\\ln\\left(1+\\tfrac35\\right)')+'.'))
SUM('77',r'\sum_{n=0}^{\infty}\frac{(-1)^n\pi^{2n+1}}{4^{2n+1}(2n+1)!}','sqrt(2)/2',sum((-1)**k*(pi/4)**(2*k+1)/factorial(2*k+1) for k in range(12)).evalf(),(m('\\sin u=\\sum\\dfrac{(-1)^nu^{2n+1}}{(2n+1)!}')+'.',m('u=\\tfrac{\\pi}4')+', so '+m('\\sin\\tfrac{\\pi}4')+'.'))
SUM('78',r'1-\ln2+\frac{(\ln2)^2}{2!}-\frac{(\ln2)^3}{3!}+\cdots','1/2',sum((-log(2))**k/factorial(k) for k in range(25)).evalf(),(m('e^u=1+u+\\tfrac{u^2}{2!}+\\cdots')+'.',m('u=-\\ln2')+', so '+m('e^{-\\ln2}=\\tfrac12')+'.'))
ask('11.10-61',TS,K+'11.10, no. 61 (p. 812)',f'Use series to find the limit. {D(r"\lim_{x\to0}\frac{x-\ln(1+x)}{x^2}")}',[('Series',m('\\ln(1+x)=x-\\tfrac{x^2}2+\\tfrac{x^3}3-\\cdots')+'.'),('Top',m('\\tfrac{x^2}2-\\tfrac{x^3}3+\\cdots')+'.'),('Divide by x²',m('\\tfrac12-\\tfrac x3+\\cdots\\to\\tfrac12')+'.')],[V('1/2',limit((x-log(1+x))/x**2,x,0),r'\lim =')],basic=1,trap='Write one term more than you think you need.')
ask('11.10-49',TS,K+'11.10, no. 49 (p. 811)',f'Use the Maclaurin series of {m("\\cos x")} to compute {m("\\cos5^\\circ")} to five decimal places.',[('Radians',m('5^\\circ=\\tfrac{\\pi}{36}\\approx0.0872665')+'.'),('Two terms',m('1-\\tfrac{x^2}2\\approx0.996192')+'.'),('Error','The next term '+m('\\tfrac{x^4}{24}\\approx0.0000024')+' is under 0.000005. Adding it gives 0.9961947.')],[R('0.99619','cos(pi/36)',r'\cos5^\circ\approx',dp=5)],trap='Series need radians.')
def T2(mk,A,qa,B,src):
    st=[('(a) '+i,j) for i,j in A[0]]+[('(b) '+i,j) for i,j in B[1]]; A[1][0]['x']='(a)'; ask(f'm{mk}-6',TS,K+'11.10, '+src,'(a) '+qa+' (b) '+B[0],st,A[1]+[B[2]],mock=mk,trap='Divide by n!. That factor is what people forget most.')
T2(1,TAY('16','x\\cos x','x*cos(x)',0,3,'x-x**3/2+x**5/24',via=sub(C_,'u=x',', then multiply every term by x'),ret=1),f'Find the first three nonzero terms of the Maclaurin series of {m("x\\cos x")}.',(f'Find the sum {m("\\displaystyle\\sum_{n=0}^{\\infty}\\frac{(-1)^n\\pi^{2n}}{6^{2n}(2n)!}")}.',[('Compare',m('\\cos u=\\sum\\dfrac{(-1)^nu^{2n}}{(2n)!}')+' with '+m('u=\\tfrac{\\pi}6')+'.')],V('sqrt(3)/2',sum((-1)**k*(pi/6)**(2*k)/factorial(2*k) for k in range(12)).evalf(),x='(b)')),'no. 16 (p. 811) and 74 (p. 812)')
T2(2,TAY('22','1/x','1/x',-3,3,'-1/3-(x+3)/9-(x+3)**2/27',ret=1),f'Find the first three terms of the Taylor series of {m("f(x)=\\tfrac1x")} at {m("a=-3")}.',(f'Use series to find {m("\\displaystyle\\lim_{x\\to0}\\frac{\\sin x-x+\\frac16x^3}{x^5}")}.',[('Series',m('\\sin x=x-\\tfrac{x^3}{3!}+\\tfrac{x^5}{5!}-\\cdots')+'.'),('Divide','Only '+m('\\tfrac{x^5}{120}')+' and higher terms are left, so the limit is '+m('\\tfrac1{120}')+'.')],V('1/120',limit((sin(x)-x+x**3/6)/x**5,x,0),x='(b)')),'no. 22 (p. 811) and 63 (p. 812)')
T2(3,TAY('23','e^{2x}','exp(2*x)',3,3,'exp(6)+2*exp(6)*(x-3)+2*exp(6)*(x-3)**2',ret=1),f'Find the first three terms of the Taylor series of {m("f(x)=e^{2x}")} at {m("a=3")}.',(f'Find the sum {m("3+\\dfrac9{2!}+\\dfrac{27}{3!}+\\dfrac{81}{4!}+\\cdots")}.',[('Compare',m('e^3=1+3+\\tfrac{9}{2!}+\\cdots')+'. The 1 is missing.'),('Sum',m('e^3-1')+'.')],V('exp(3)-1',sum(Integer(3)**k/factorial(k) for k in range(1,45)).evalf(),x='(b)')),'no. 23 (p. 811) and 79 (p. 812)')
T2(4,TAY('47','xe^{-x}','x*exp(-x)',0,4,'x-x**2+x**3/2-x**4/6',via=sub(r'e^u=1+u+\tfrac{u^2}{2!}+\tfrac{u^3}{3!}+\cdots','u=-x',', then multiply every term by x'),ret=1),f'Find the first four nonzero terms of the Maclaurin series of {m("xe^{-x}")}.',(f'Use the series of {m("e^x")} to compute {m("1/\\sqrt[10]{e}")} to five decimal places.',[('Rewrite',m('e^{-0.1}')+'.'),('Add terms',m('1-0.1+0.005-0.000167+0.000004\\approx0.90484')+'.')],R('0.90484','exp(-Rational(1,10))',dp=5,x='(b)')),'no. 47 (p. 811) and 50 (p. 812)')
# ---------------------------------------------------------------- FTC 4.3 (p. 327-328)
def FD(no,name,integrand,lo,hi,val,mock=0,basic=0,v='t',ret=0,**o):
    f=E(integrand); lo,hi=E(lo),E(hi); up=f.subs(t,hi)*diff(hi,x) if hi.has(x) else 0; dn=f.subs(t,lo)*diff(lo,x) if lo.has(x) else 0; ch=up-dn
    it=lambda q:tx(q).replace('t',v) if v!='t' else tx(q)
    I=r'\int_{%s}^{%s} %s\,d%s'%(tx(lo),tx(hi),o.get('tex') or tx(f),v); st=[]
    if hi.has(x): st.append(('Upper limit','Put the upper limit into the function'+(', then multiply by its derivative (chain rule)' if diff(hi,x)!=1 else '')+f': {m(tx(f.subs(t,hi))+("" if diff(hi,x)==1 else r"\cdot "+(tx(diff(hi,x)) if not diff(hi,x).is_negative and not isinstance(diff(hi,x),Add) else "("+tx(diff(hi,x))+")")))}.'))
    if lo.has(x): st.append(('Lower limit','The same with the lower limit, but with a minus sign'+f': {m("-"+tx(f.subs(t,lo))+("" if diff(lo,x)==1 else r"\cdot "+"("+tx(diff(lo,x))+")"))}.'))
    st.append(('Result',m("%s'(x)=%s"%(name,o.get('res') or tx(E(val))))+'.')); part=V(val,ch,"%s'(x) ="%name)
    if ret: return I,st,part
    ask('4.3-'+no,FT,f'{K}4.3, no. {no} (p. {327 if int(no)<33 else 328})',f'Find the derivative. {D(name+"(x)="+I)}',st,[part],basic=basic,trap="Only t is replaced. Don't integrate first, and don't forget the chain rule for a limit like x³.")
FD('7','g','sqrt(t+t**3)','0','x','sqrt(x+x**3)',basic=1)
FD('8','g','cos(t**2)','1','x','cos(x**2)',basic=1)
FD('11','F','sqrt(1+sec(t))','x','0','-sqrt(1+sec(x))',basic=1)
FD('13','h','sin(t)**4','2','1/x','-sin(1/x)**4/x**2')
FD('15','y','t/(1+t**3)','1','3*x+2','3*(3*x+2)/(1+(3*x+2)**3)')
FD('16','y','cos(t)**2','0','x**4','4*x**3*cos(x**4)**2')
FD('53','g','(t**2-1)/(t**2+1)','2*x','3*x','3*(9*x**2-1)/(9*x**2+1)-2*(4*x**2-1)/(4*x**2+1)')
FD('54','g','t*sin(t)','1-2*x','1+2*x','2*(1+2*x)*sin(1+2*x)+2*(1-2*x)*sin(1-2*x)')
def bar(F,lo,hi): F=E(F); return simplify(F.subs(x,E(hi)))-simplify(F.subs(x,E(lo)))
def DI(no,ftex,f,Fs,lo,hi,val,pre=None,mock=0,basic=0,var='x',ret=0,sec=None,pg=None,topic=DF,**o):
    f=E(f); F=E(Fs)
    if not close(diff(F,x),f): BAD.append((no,'antiderivative',Fs))
    ch=N(Integral(f,(x,E(lo),E(hi))),20); st=list(pre or [])+[('Antiderivative',m("F(%s)=%s"%(var,tx(F).replace('x',var) if var!='x' else tx(F)))+'.'),('Top minus bottom',m('F(%s)-F(%s)=%s-\\left(%s\\right)=%s'%(tx(E(hi)),tx(E(lo)),tx(simplify(F.subs(x,E(hi)))),tx(simplify(F.subs(x,E(lo)))),tx(E(val))))+'.')]
    if abs(N(E(val))-ch)>1e-9: BAD.append((no,val,ch))
    I=r'\int_{%s}^{%s} %s\,d%s'%(tx(E(lo)),tx(E(hi)),ftex,var); part=V(val,None)
    if ret: return I,st,part
    ask('4.3-'+no,topic,f'{K}4.3, no. {no} (p. {327 if int(no)<33 else 328})',f'Evaluate. {D(I)}',st,[part],basic=basic,trap='Bracket the whole lower value, so the minus sign reaches every term.')
DI('19','(x^2+2x-4)','x**2+2*x-4','x**3/3+x**2-4*x',1,3,'26/3',basic=1)
DI('23',r'\sqrt x','sqrt(x)','2*x**Rational(3,2)/3',1,9,'52/3',basic=1)
DI('25',r'\sin\theta','sin(x)','-cos(x)','pi/6','pi','1+sqrt(3)/2',var=r'\theta')
DI('27','(u+2)(u-3)','(x+2)*(x-3)','x**3/3-x**2/2-6*x',0,1,'-37/6',var='u',pre=[('Multiply out',m('u^2-u-6')+'.')])
DI('28',r'(4-t)\sqrt t','(4-x)*sqrt(x)','8*x**Rational(3,2)/3-2*x**Rational(5,2)/5',0,4,'128/15',var='t',pre=[('Powers',m('4t^{1/2}-t^{3/2}')+'.')])
DI('29',r'\frac{2+x^2}{\sqrt x}','(2+x**2)/sqrt(x)','4*sqrt(x)+2*x**Rational(5,2)/5',1,4,'82/5',pre=[('Split the fraction',m('2x^{-1/2}+x^{3/2}')+'.')])
DI('31',r'\csc t\cot t','csc(x)*cot(x)','-csc(x)','pi/6','pi/2','1',var='t')
DI('34',r'\frac{s^4+1}{s^2}','(x**4+1)/x**2','x**3/3-1/x',1,2,'17/6',var='s',pre=[('Split the fraction',m('s^2+s^{-2}')+'.')])
ask('4.3-49',DF,K+'4.3, no. 49 (p. 328)',f'What is wrong? {D(r"\int_{-2}^{1}x^{-4}\,dx=\left[\frac{x^{-3}}{-3}\right]_{-2}^{1}=-\frac38")}',[('Look at the function',m('x^{-4}')+' isn\'t defined at 0, and 0 lies between −2 and 1.'),('Conclude','The Fundamental Theorem needs a continuous function on the whole interval. Another warning: the function is positive, so the answer can\'t be negative.')],[PICK(['The antiderivative is wrong','The function isn\'t continuous on [−2, 1]','The limits were swapped','Nothing is wrong'],1)],trap='Before you use the theorem, look for a zero in the bottom.')
ask('4.3-61',DF,K+'4.3, no. 61 (p. 328)',f'{m("f(1)=12")}, {m("f\\,'")} is continuous and {m("\\int_1^4f\\,'(x)\\,dx=17")}. Find {m("f(4)")}.',[('Fundamental Theorem',m("\\int_1^4f\\,'(x)\\,dx=f(4)-f(1)")+'.'),('Solve',m('f(4)=17+12=29')+'.')],[V('29','17+12','f(4) =')],basic=1,trap='The integral of a rate is the change, not the final value.')
def F2(mk,A,B,src):
    st=[('(a) '+i,j) for i,j in A[1]]+[('(b) '+i,j) for i,j in B[1]]; pa,pb=dict(A[2],x='(a)'),dict(B[2],x='(b)'); ask(f'm{mk}-7',FT,K+'4.3, '+src,f"(a) Find the derivative of {m('g(x)='+A[0].replace('int',"displaystyle\\int",1) if 0 else r'\displaystyle g(x)='+A[0])}. (b) Evaluate {m(r'\displaystyle '+B[0])}.",st,[pa,pb],mock=mk,trap='In (a) multiply by the derivative of the limit. In (b) bracket the lower value.')
F2(1,FD('14','g','t**2/(t**4+1)','1','sqrt(x)','sqrt(x)/(2*(x**2+1))',ret=1,res=r'\frac{x}{x^2+1}\cdot\frac1{2\sqrt x}=\frac{\sqrt x}{2(x^2+1)}'),DI('35',r'\frac{v^5+3v^6}{v^4}','(x**5+3*x**6)/x**4','x**2/2+x**3',1,2,'17/2',var='v',ret=1,pre=[('Split the fraction',m('v+3v^2')+'.')]),'no. 14 (p. 327) and 35 (p. 328)')
F2(2,FD('18','g','sqrt(1+t**2)','sin(x)','1','-cos(x)*sqrt(1+sin(x)**2)',ret=1),DI('33','(1+r)^3','(1+x)**3','(1+x)**4/4',0,1,'15/4',var='r',ret=1),'no. 18 (p. 327) and 33 (p. 328)')
F2(3,FD('55','g','cos(t**2)','sqrt(x)','x**3','3*x**2*cos(x**6)-cos(x)/(2*sqrt(x))',ret=1),DI('30','(3u-2)(u+1)','(3*x-2)*(x+1)','x**3+x**2/2-2*x',-1,2,'9/2',var='u',ret=1,pre=[('Multiply out',m('3u^2+u-2')+'.')]),'no. 55 (p. 328) and 30 (p. 327)')
F2(4,FD('56','g','1/sqrt(2+t**4)','tan(x)','x**2','2*x/sqrt(2+x**8)-sec(x)**2/sqrt(2+tan(x)**4)',ret=1),DI('32',r'\csc^2\theta','csc(x)**2','-cot(x)','pi/4','pi/3','1-sqrt(3)/3',var=r'\theta',ret=1),'no. 56 (p. 328) and 32 (p. 327)')
# ---------------------------------------------------------------- approximate integration 7.7 (p. 564)
def TM(no,ftex,f,lo,hi,nn,vT,vM,mock=0,basic=0,dp=6,var='x',tail=None,lim0=None,pg=564):
    F=lambdify(x,E(f),'mpmath'); import mpmath as mp; lo,hi=E(lo),E(hi); H=(hi-lo)/nn; fx=lambda z:mp.mpf(1)*F(mp.mpf(N(z,30)))
    xs=[lo+i*H for i in range(nn+1)]; ms=[lo+(i+Rational(1,2))*H for i in range(nn)]; Tn=float(N(H,30))*float(fx(xs[0])+2*sum(fx(z) for z in xs[1:-1])+fx(xs[-1]))/2; Mn=float(N(H,30))*float(sum(fx(z) for z in ms))
    g=lambda z:f'{float(z):.6g}'
    st=[('Width',m(r"\Delta x=\dfrac{%s-%s}{%d}=%s"%(tx(hi),tx(lo),nn,tx(H)))+'.'),
        ('Trapezoidal rule',D(r"T_{%d}=\frac{\Delta x}2\big[f(x_0)+2f(x_1)+\cdots+2f(x_{%d})+f(x_{%d})\big]\approx %s"%(nn,nn-1,nn,vT))+'Values: '+', '.join(m(f'f({g(N(z))})\\approx{float(fx(z)):.6f}') for z in xs)+'.'),
        ('Midpoint rule',D(r"M_{%d}=\Delta x\big[f(\bar x_1)+\cdots+f(\bar x_{%d})\big]\approx %s"%(nn,nn,vM))+'Values: '+', '.join(m(f'f({g(N(z))})\\approx{float(fx(z)):.6f}') for z in ms)+'.')]
    pr=[R(vT,Tn,f'T_{{{nn}}}\\approx',dp=dp),R(vM,Mn,f'M_{{{nn}}}\\approx',dp=dp)]
    ask(f'm{mock}-8' if mock else '7.7-'+no,NI,f'{K}7.7, no. {no} (p. {pg})',f'Approximate {m(r"\displaystyle\int_{%s}^{%s}%s\,d%s"%(tx(lo),tx(hi),ftex,var))} with {m(f"n={nn}")}: use the trapezoidal rule and the midpoint rule ({ {4:"four",6:"six"}[dp]} decimal places).',st,pr,mock=mock,basic=basic,trap='In the trapezoidal rule the two end values count once, all others twice.'+(' Set the calculator to radians.' if any(k in f for k in('sin','cos')) else ''))
def calc(f,lo,hi,nn):
    F=lambdify(x,E(f),'math'); lo,hi=float(N(E(lo))),float(N(E(hi))); H=(hi-lo)/nn
    return f'{H*((F(lo)+F(hi))/2+sum(F(lo+i*H) for i in range(1,nn))):.6f}',f'{H*sum(F(lo+(i+.5)*H) for i in range(nn)):.6f}'
def TMx(no,ftex,f,lo,hi,nn,**o): TM(no,ftex,f,lo,hi,nn,*calc(f,lo,hi,nn),**o)
TMx('3',r'\cos(x^2)','cos(x**2)',0,1,4,basic=1)
TMx('8',r'\frac1{1+x^6}','1/(1+x**6)',0,2,8)
TMx('10',r'\sqrt[3]{1+\cos x}','(1+cos(x))**(1/3)',0,'pi/2',4,basic=1)
TMx('12','e^{1/x}','exp(1/x)',1,3,8)
TMx('16',r'\frac{\sin t}t','sin(x)/x',1,3,4,var='t',basic=1)
TMx('17',r'\ln(1+e^x)','ln(1+exp(x))',0,4,8)
TMx('6',r'x\cos x','x*cos(x)',0,'pi',4,mock=1)
TMx('20 (with n = 4)','e^{1/x}','exp(1/x)',1,2,4,mock=2)
TMx('27 (with n = 6)','x^4','x**4',0,2,6,mock=3)
TMx('28 (with n = 6)',r'\frac1{\sqrt x}','1/sqrt(x)',1,4,6,mock=4)
def DAT(id,src,q,vals,H,val,unit,trap): ask(id,NI,src,q,[('Midpoints','Take the values in the middle of each strip: '+', '.join(str(z) for z in vals)+'.'),('Multiply by the width',m(f'{H}\\,({"+".join(str(z) for z in vals)})={val}')+(' '+unit if unit else '')+'.')],[V(val,H*sum(Rational(str(z)) for z in vals),r'\approx',r=unit)],trap=trap)
DAT('7.7-31',K+'7.7, no. 31a (p. 565)',f'Estimate {m("\\int_1^5f(x)\\,dx")} with the midpoint rule and {m("n=4")}. Values: {m("f(1)=2.4")}, {m("f(1.5)=2.9")}, {m("f(2)=3.3")}, {m("f(2.5)=3.6")}, {m("f(3)=3.8")}, {m("f(3.5)=4.0")}, {m("f(4)=4.1")}, {m("f(4.5)=3.9")}, {m("f(5)=3.5")}.',[2.9,3.6,4.0,3.9],1,'72/5','','Four strips from 1 to 5 are 1 wide, so the midpoints are 1.5, 2.5, 3.5, 4.5.')
DAT('5.2-44',K+'5.2, no. 44 (p. 375)','A 10 m log has these cross-section areas (m²) every metre from 0 to 10: 0.68, 0.65, 0.64, 0.61, 0.58, 0.59, 0.53, 0.55, 0.52, 0.50, 0.48. Estimate its volume with the midpoint rule and n = 5.',[0.65,0.61,0.59,0.55,0.50],2,'29/5','m³','Five strips are 2 m wide. Their middles are at 1, 3, 5, 7 and 9 m.')
DAT('5.1-47',K+'5.1, no. 47 (p. 363)','Two cars start side by side. After 0, 1, …, 10 s Chris drives 0, 20, 32, 46, 54, 62, 69, 75, 81, 86, 90 mi/h and Kelly 0, 22, 37, 52, 61, 71, 80, 86, 93, 98, 102 mi/h. Use the midpoint rule with n = 5 for the integral of (Kelly − Chris), in mi/h times seconds.',[2,6,9,11,12],2,'80','','To get feet, multiply by 5280/3600: about 117 ft. Kelly drives that much farther.')
# ---------------------------------------------------------------- improper, type 1, 7.8 (p. 574)
def IMP(no,ftex,f,Fs,lo,hi,val,mock=0,basic=0,var='x',pre=None,ret=0):
    f=E(f); F=E(Fs); lo,hi=E(lo),E(hi)
    if not close(diff(F,x),f): BAD.append((no,'antiderivative',Fs))
    Fx=tx(F).replace('x',var) if var!='x' else tx(F); st=list(pre or [])+[('Antiderivative',m(f'F({var})='+Fx)+'.')]; I=r'\int_{%s}^{%s} %s\,d%s'%(tx(lo),tx(hi),ftex,var); tot=0; div=False
    lims=[]
    for z,sg in((hi,1),(lo,-1)):
        L=limit(F,x,z) if z in(oo,-oo) else simplify(F.subs(x,z)); lims.append((z,L))
        if z in(oo,-oo): st.append(('Limit',m(r'\lim_{%s\to %s}F(%s)=%s'%(var,tx(z),var,tx(L)) if L.is_finite is not False and not isinstance(L,AccumBounds) else r'F(%s)\text{ has no finite limit as }%s\to %s'%(var,var,tx(z)))+'.'))
        if L in(oo,-oo) or isinstance(L,AccumBounds): div=True
        else: tot+=sg*L
    if div!=(val=='div'): BAD.append((no,'div?',lims))
    if div: st.append(('Conclude','One limit isn\'t finite, so the integral diverges.')); part=NONE('')
    else: st.append(('Subtract',m('%s-\\left(%s\\right)=%s'%(tx(lims[0][1]),tx(lims[1][1]),tx(E(val))))+'. It converges.')); part=V(val,tot,u='Divergent')
    if ret: return I,st,part
    ask('7.8-'+no,IM,f'{K}7.8, no. {no} (p. {574 if int(no)<33 else 575})',f'Evaluate the integral, or say that it diverges. {D(I)}',st,[part],basic=basic,trap='Write the limit. Marks are lost when ∞ is put in like a number.')
IMP('5',r'\frac1{(x-2)^{3/2}}','(x-2)**Rational(-3,2)','-2/sqrt(x-2)',3,oo,'2',basic=1)
IMP('6',r'\frac1{\sqrt[4]{1+x}}','(1+x)**Rational(-1,4)','4*(1+x)**Rational(3,4)/3',0,oo,'div',basic=1)
IMP('8',r'\frac1{(2x+1)^3}','1/(2*x+1)**3','-1/(4*(2*x+1)**2)',1,oo,'1/36',basic=1)
IMP('9','e^{-5p}','exp(-5*x)','-exp(-5*x)/5',2,oo,'exp(-10)/5',var='p',basic=1)
IMP('10','2^r','2**x','2**x/ln(2)',-oo,0,'1/ln(2)',var='r')
IMP('11',r'\frac{x^2}{\sqrt{1+x^3}}','x**2/sqrt(1+x**3)','2*sqrt(1+x**3)/3',0,oo,'div',pre=[('Substitute',m('u=1+x^3')+'.')])
IMP('13','xe^{-x^2}','x*exp(-x**2)','-exp(-x**2)/2',-oo,oo,'0',pre=[('Substitute',m('u=-x^2')+'. Both ends are infinite, so both limits must exist.')])
IMP('14',r'\frac{e^{-1/x}}{x^2}','exp(-1/x)/x**2','exp(-1/x)',1,oo,'1-exp(-1)',pre=[('Substitute',m('u=-\\tfrac1x')+', '+m('du=\\tfrac1{x^2}dx')+'.')])
IMP('17',r'\frac1{x^2+x}','1/(x**2+x)','ln(x/(x+1))',1,oo,'ln(2)',pre=[('Split',m('\\dfrac1{x(x+1)}=\\dfrac1x-\\dfrac1{x+1}')+'. Put both logarithms together before the limit.')])
IMP('19','ze^{2z}','x*exp(2*x)','x*exp(2*x)/2-exp(2*x)/4',-oo,0,'-1/4',var='z',pre=[('By parts',m('u=z,\\ dv=e^{2z}dz')+'.')])
IMP('20','ye^{-3y}','x*exp(-3*x)','-x*exp(-3*x)/3-exp(-3*x)/9',2,oo,'7*exp(-6)/9',var='y',pre=[('By parts',m('u=y,\\ dv=e^{-3y}dy')+'.')])
IMP('22',r'\frac{\ln x}{x^2}','ln(x)/x**2','-ln(x)/x-1/x',1,oo,'1',pre=[('By parts',m('u=\\ln x,\\ dv=x^{-2}dx')+'.')])
IMP('24',r'\frac1{x(\ln x)^2}','1/(x*ln(x)**2)','-1/ln(x)','E',oo,'1',pre=[('Substitute',m('u=\\ln x')+'.')])
def I2(mk,A,B,src):
    st=[('(a) '+i,j) for i,j in A[1]]+[('(b) '+i,j) for i,j in B[1]]; pa,pb=dict(A[2],x='(a)',u='Divergent'),dict(B[2],x='(b)',u='Divergent')
    ask(f'm{mk}-9',IM,K+'7.8, '+src,f'Evaluate each integral, or say that it diverges. {D(r"\text{(a)}\quad "+A[0])}{D(r"\text{(b)}\quad "+B[0])}',st,[pa,pb],mock=mk,trap='Write the limit. Marks are lost when ∞ is put in like a number.')
I2(1,IMP('7',r'\frac1{3-4x}','1/(3-4*x)','-ln(3-4*x)/4',-oo,0,'div',ret=1),IMP('23',r'\frac{z}{z^4+4}','x/(x**4+4)','atan(x**2/2)/4',-oo,0,'-pi/8',var='z',ret=1,pre=[('Substitute',m('u=z^2')+'.')]),'no. 7 and 23 (p. 574)')
I2(2,IMP('18',r'\frac{dv}{v^2+2v-3}'.replace('dv','1'),'1/(x**2+2*x-3)','ln((x-1)/(x+3))/4',2,oo,'ln(5)/4',var='v',ret=1,pre=[('Split',m('\\dfrac1{(v-1)(v+3)}=\\tfrac14\\left(\\dfrac1{v-1}-\\dfrac1{v+3}\\right)')+'.')]),IMP('15',r'\sin^2\alpha','sin(x)**2','x/2-sin(2*x)/4',0,oo,'div',var=r'\alpha',ret=1,pre=[('Rewrite',m('\\sin^2\\alpha=\\tfrac12(1-\\cos2\\alpha)')+'.')]),'no. 18 and 15 (p. 574)')
I2(3,IMP('25',r'e^{-\sqrt y}','exp(-sqrt(x))','-2*(sqrt(x)+1)*exp(-sqrt(x))',0,oo,'2',var='y',ret=1,pre=[('Substitute',m('w=\\sqrt y,\\ dy=2w\\,dw')+', then by parts.')]),IMP('16',r'\sin\theta\,e^{\cos\theta}','sin(x)*exp(cos(x))','-exp(cos(x))',0,oo,'div',var=r'\theta',ret=1,pre=[('Substitute',m('u=\\cos\\theta')+'.')]),'no. 25 and 16 (p. 574)')
I2(4,IMP('26',r'\frac1{\sqrt x+x\sqrt x}','1/(sqrt(x)+x*sqrt(x))','2*atan(sqrt(x))',1,oo,'pi/2',ret=1,pre=[('Substitute',m('u=\\sqrt x')+'.')]),IMP('12','(y^3-3y^2)','x**3-3*x**2','x**4/4-x**3',-oo,oo,'div',var='y',ret=1),'no. 26 and 12 (p. 574)')
# ---------------------------------------------------------------- area 5.1 (p. 362 = PDF page 394)
def AREA(no,qtex,pieces,val,cuts=None,mock=0,basic=0,var='x',ret=0,pre=None,pg=362):
    """pieces: (top, bottom, antiderivative of the difference, from, to)"""
    v=E(var); st=list(pre or []); tot=0; I=[]; 
    if cuts: st.append(('Where they meet',cuts))
    for tp,bt,Fs,lo,hi in pieces:
        d=E(tp)-E(bt); F=E(Fs); lo,hi=E(lo),E(hi)
        if not close(diff(F,v),d): BAD.append((no,'antiderivative',Fs))
        for i in range(1,20):
            if N(d.subs(v,lo+(hi-lo)*Rational(i,20)))<-1e-9: BAD.append((no,'top/bottom')); break
        tot+=F.subs(v,hi)-F.subs(v,lo); I.append((d,F,lo,hi,tp,bt))
    st.append(('Top minus bottom' if var=='x' else 'Right minus left',D('A='+'+'.join(r'\int_{%s}^{%s}\left[%s-\left(%s\right)\right]d%s'%(tx(lo),tx(hi),tx(E(tp)),tx(E(bt)),var) for d,F,lo,hi,tp,bt in I))))
    st.append(('Integrate',D('+'.join(r'\left[%s\right]_{%s}^{%s}'%(tx(F),tx(lo),tx(hi)) for d,F,lo,hi,tp,bt in I)+'='+tx(E(val))))); part=V(val,tot,'A =')
    if ret: return st,part
    ask('5.1-'+no,AR,f'{K}5.1, no. {no} (p. {pg})',f'Find the area enclosed by {qtex}.',st,[part],basic=basic,trap='If the curves cross inside the interval, split the integral there.')
A_=lambda *q:', '.join(m(i) for i in q)
AREA('5',A_('y=x+1','y=9-x^2','x=-1','x=2'),[('9-x**2','x+1','8*x-x**2/2-x**3/3',-1,2)],'39/2',basic=1)
AREA('6',A_('y=\\sin x','y=x','x=\\pi/2','x=\\pi'),[('x','sin(x)','x**2/2+cos(x)','pi/2','pi')],'3*pi**2/8-1')
AREA('8',A_('y=x^2-4x','y=2x'),[('2*x','x**2-4*x','3*x**2-x**3/3',0,6)],'36',cuts=m('x^2-4x=2x')+' gives '+m('x=0,\\ 6')+'.',basic=1)
AREA('10',A_('y=\\sin x','y=2x/\\pi','x\\ge0'),[('sin(x)','2*x/pi','-cos(x)-x**2/pi',0,'pi/2')],'1-pi/4',cuts=m('x=0')+' and '+m('x=\\pi/2')+'.')
AREA('12',A_('4x+y^2=12','x=y'),[('3-y**2/4','y','3*y-y**3/12-y**2/2',-6,2)],'64/3',cuts=m('4y+y^2=12')+' gives '+m('y=-6,\\ 2')+'. Integrate over y.',var='y')
AREA('13',A_('y=12-x^2','y=x^2-6'),[('12-x**2','x**2-6','18*x-2*x**3/3',-3,3)],'72',cuts=m('2x^2=18')+' gives '+m('x=\\pm3')+'.',basic=1)
AREA('14',A_('y=x^2','y=4x-x^2'),[('4*x-x**2','x**2','2*x**2-2*x**3/3',0,2)],'8/3',cuts=m('2x^2=4x')+' gives '+m('x=0,\\ 2')+'.',basic=1)
AREA('17',A_('x=2y^2','x=4+y^2'),[('4+y**2','2*y**2','4*y-y**3/3',-2,2)],'32/3',cuts=m('y^2=4')+' gives '+m('y=\\pm2')+'. Integrate over y.',var='y')
AREA('22',A_('y=x^3','y=x'),[('x**3','x','x**4/4-x**2/2',-1,0),('x','x**3','x**2/2-x**4/4',0,1)],'1/2',cuts=m('x^3=x')+' gives '+m('x=-1,0,1')+'. They swap places at 0.')
AREA('24',A_('y=\\cos x','y=1-\\cos x','0\\le x\\le\\pi'),[('cos(x)','1-cos(x)','2*sin(x)-x',0,'pi/3'),('1-cos(x)','cos(x)','x-2*sin(x)','pi/3','pi')],'2*sqrt(3)+pi/3',cuts=m('\\cos x=\\tfrac12')+' gives '+m('x=\\pi/3')+'. They swap places there.')
AREA('26',A_('y=3x-x^2','y=x','x=3'),[('3*x-x**2','x','x**2-x**3/3',0,2),('x','3*x-x**2','x**3/3-x**2',2,3)],'8/3',cuts=m('x=0')+' and '+m('x=2')+'. They swap places at 2.')
# ---------------------------------------------------------------- volume 5.2 (p. 374 = PDF page 406)
def VOL(no,qtex,axis,outer,inner,Fs,lo,hi,val,mock=0,basic=0,var='x',ret=0,cuts=None,pg=374):
    """V = pi * integral of outer^2 - inner^2; Fs = antiderivative of outer^2 - inner^2"""
    v=E(var); O,i_=E(outer),E(inner); F=E(Fs); lo,hi=E(lo),E(hi)
    if not close(diff(F,v),O**2-i_**2): BAD.append((no,'antiderivative'))
    if any(N((O**2-i_**2).subs(v,lo+(hi-lo)*Rational(k,20)))<-1e-9 for k in range(1,20)): BAD.append((no,'outer/inner'))
    st=[]; 
    if cuts: st.append(('Limits',cuts))
    st.append(('Slice at right angles to the axis','Discs: '+m('R='+tx(O))+'.' if i_==0 else 'Washers: outer '+m('R='+tx(O))+', inner '+m('r='+tx(i_))+'.'))
    st.append(('Set up',D(r'V=\pi\int_{%s}^{%s}\left[%s\right]d%s'%(tx(lo),tx(hi),r'\left(%s\right)^2'%tx(O)+('' if i_==0 else r'-\left(%s\right)^2'%tx(i_)),var))))
    st.append(('Integrate',D(r'\pi\left[%s\right]_{%s}^{%s}=%s'%(tx(F),tx(lo),tx(hi),tx(E(val)))))); part=V(val,pi*(F.subs(v,hi)-F.subs(v,lo)),'V =')
    if ret: return st,part
    ask('5.2-'+no,VO,f'{K}5.2, no. {no} (p. {pg})',f'The region bounded by {qtex} is rotated about {axis}. Find the volume.',st,[part],basic=basic,trap='Square each radius on its own: R² − r², never (R − r)².')
XA,YA='the x-axis','the y-axis'
VOL('2',A_('y=1/x','y=0','x=1','x=4'),XA,'1/x','0','-1/x',1,4,'3*pi/4',basic=1)
VOL('3',A_('y=\\sqrt{x-1}','y=0','x=5'),XA,'sqrt(x-1)','0','x**2/2-x',1,5,'8*pi',basic=1)
VOL('4',A_('y=\\sqrt{25-x^2}','y=0','x=2','x=4'),XA,'sqrt(25-x**2)','0','25*x-x**3/3',2,4,'94*pi/3',basic=1)
VOL('5',A_('x=2\\sqrt y','x=0','y=9'),YA,'2*sqrt(y)','0','2*y**2',0,9,'162*pi',var='y',basic=1)
VOL('7',A_('y=x^3','y=x','x\\ge0'),XA,'x','x**3','x**3/3-x**7/7',0,1,'4*pi/21',cuts=m('x^3=x')+' gives 0 and 1.')
VOL('8',A_('y=6-x^2','y=2'),XA,'6-x**2','2','32*x-4*x**3+x**5/5',-2,2,'384*pi/5',cuts=m('6-x^2=2')+' gives '+m('x=\\pm2')+'.')
VOL('9',A_('y^2=x','x=2y'),YA,'2*y','y**2','4*y**3/3-y**5/5',0,2,'64*pi/15',var='y',cuts=m('y^2=2y')+' gives 0 and 2.')
VOL('12',A_('y=x^3','y=1','x=2'),'the line '+m('y=-3'),'x**3+3','4','x**7/7+3*x**4/2-7*x',1,2,'471*pi/14',cuts=m('x^3=1')+' gives 1; up to 2.')
VOL('17',A_('x=y^2','x=1-y^2'),'the line '+m('x=3'),'3-y**2','2+y**2','5*y-10*y**3/3','-1/sqrt(2)','1/sqrt(2)','10*sqrt(2)*pi/3',var='y',cuts=m('2y^2=1')+' gives '+m('y=\\pm1/\\sqrt2')+'.')
def AV(mk,A,qa,B,qb,ax,src):
    st=[('(a) '+i,j) for i,j in A[0]]+[('(b) '+i,j) for i,j in B[0]]; pa,pb=dict(A[1],x='(a)'),dict(B[1],x='(b)')
    ask(f'm{mk}-10',AR,K+src,f'(a) Find the area enclosed by {qa}. (b) The region bounded by {qb} is rotated about {ax}. Find the volume.',st,[pa,pb],mock=mk,trap='Area: top minus bottom. Volume: R² − r², never (R − r)².')
AV(1,AREA('9','',[('sqrt(x+3)','(x+3)/2','2*(x+3)**Rational(3,2)/3-(x+3)**2/4',-3,1)],'4/3',cuts='Square both sides: '+m('x=-3')+' and '+m('x=1')+'.',ret=1),A_('y=\\sqrt{x+3}','y=(x+3)/2'),VOL('13','','','2','sec(x)','4*x-tan(x)','-pi/3','pi/3','2*pi*(4*pi/3-sqrt(3))',cuts=m('1+\\sec x=3')+' gives '+m('x=\\pm\\pi/3')+'. Measure both curves from y = 1.',ret=1),A_('y=1+\\sec x','y=3','-\\pi/3\\le x\\le\\pi/3'),'the line '+m('y=1'),'5.1, no. 9 (p. 362) and 5.2, no. 13 (p. 374)')
AV(2,AREA('21','',[('cos(x)','1-2*x/pi','sin(x)-x+x**2/pi',0,'pi/2'),('1-2*x/pi','cos(x)','x-x**2/pi-sin(x)','pi/2','pi')],'2-pi/2',cuts=m('x=0,\\ \\pi/2,\\ \\pi')+'. They swap places at '+m('\\pi/2')+'.',ret=1),A_('y=\\cos x','y=1-2x/\\pi'),VOL('10','','','2-y**2','y**4','4*y-4*y**3/3+y**5/5-y**9/9',-1,1,str(pi*2*(4-Rational(4,3)+Rational(1,5)-Rational(1,9))),var='y',cuts=m('y^4+y^2=2')+' gives '+m('y=\\pm1')+'.',ret=1),A_('x=2-y^2','x=y^4'),YA,'5.1, no. 21 (p. 362) and 5.2, no. 10 (p. 374)')
AV(3,AREA('16','',[('2-cos(x)','cos(x)','2*x-2*sin(x)',0,'2*pi')],'4*pi',cuts='They only touch at '+m('x=0')+' and '+m('2\\pi')+'.',ret=1),A_('y=\\cos x','y=2-\\cos x','0\\le x\\le2\\pi'),VOL('15','','','2-y**Rational(1,3)','1','3*y-3*y**Rational(4,3)+3*y**Rational(5,3)/5',0,1,'3*pi/5',var='y',ret=1),A_('y=x^3','y=0','x=1'),'the line '+m('x=2'),'5.1, no. 16 (p. 362) and 5.2, no. 15 (p. 374)')
AV(4,AREA('15','',[('8*cos(x)','sec(x)**2','8*sin(x)-tan(x)','-pi/3','pi/3')],'6*sqrt(3)',cuts='The ends are '+m('x=\\pm\\pi/3')+', where both are 4.',ret=1),A_('y=\\sec^2x','y=8\\cos x','-\\pi/3\\le x\\le\\pi/3'),VOL('14','','','cos(x)+1','sin(x)+1','sin(2*x)/2+2*sin(x)+2*cos(x)',0,'pi/4','pi*(2*sqrt(2)-Rational(3,2))',ret=1),A_('y=\\sin x','y=\\cos x','0\\le x\\le\\pi/4'),'the line '+m('y=-1'),'5.1, no. 15 (p. 362) and 5.2, no. 14 (p. 374)')
