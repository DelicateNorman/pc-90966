"""Rigorous impedance comparisons using real balls. Run with python-flint."""
from pathlib import Path
from fractions import Fraction
from copy import deepcopy
import json
from flint import arb,ctx
ctx.prec=300

def require(x):
    if not x:
        raise ArithmeticError('certificate failed')

def ball(q):
    return arb(q.numerator)/q.denominator

def sign(profile,point):
    a,b,h,l=profile
    u,k=point
    require(0<a<b<1 and min(h,l)>0 and a<u<1 and k>0)
    oscillatory=u>b
    critical=u==b
    a,b,h,l,u,k=map(ball,(a,b,h,l,u,k))
    d=(1-u).sqrt()
    A=(a*(u-a)).sqrt()
    theta=k*h*A/a
    require(theta<arb.pi()/2)
    top=A*theta.tan()
    if critical:
        bottom=d/(1+d*k*l/b)
    elif oscillatory:
        B=(b*(u-b)).sqrt()
        angle=(d/B).atan()-k*l*B/b
        require(angle>0)
        bottom=B*angle.tan()
    else:
        B=(b*(b-u)).sqrt()
        t=(k*l*B/b).tanh()
        bottom=B*(d+B*t)/(B+d*t)
    F=top-bottom
    require(abs(F)>arb('1e-28'))
    return 1 if F>0 else -1

def verify(data,count):
    p,q=[tuple(map(Fraction,row)) for row in data['models']]
    require(len(p)==len(q)==4 and p!=q and len(data['probes'])==count+1)
    fixed={2:[2,3],4:[0,3],5:[3]}[count]
    require(all((p[j]==q[j])==(j in fixed) for j in range(4)))
    previous=1
    signs=[]
    for i,row in enumerate(data['probes']):
        point=tuple(map(Fraction,row))
        require(point[0]<previous)
        a,b=sign(p,point),sign(q,point)
        require(a==(-1)**(i+1) and a==-b)
        signs.append(a)
        previous=point[0]
    return signs

for name,count in [('two',2),('four',4),('five',5)]:
    data=json.loads(Path(__file__).with_name(name+'.json').read_text())
    print(name,verify(data,count))
    for test in range(4):
        bad=deepcopy(data)
        if test==0:
            bad['probes'][-1][1]='100000'
        elif test==1:
            bad['probes'][1]=bad['probes'][0]
        elif test==2:
            bad['models'][0][3]='1.00001'
        else:
            bad['probes'][-1][1]='0.000000001'
        try:
            verify(bad,count)
        except ArithmeticError:
            continue
        raise AssertionError('corrupt example accepted')
print('All separations exceed 1e-28 in impedance. Twelve negative controls rejected.')
