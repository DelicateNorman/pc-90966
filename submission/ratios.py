"""Diagnostics using transfer matrix derivatives, including the turning point."""
from mpmath import mp as m
m.dps=70

def check(row):
    a,b,h,l=map(m.mpf,row)
    u0=sorted(set([b,(a+b)/2,(1+b)/2]+[a+(1-a)*j/12 for j in range(2,12)]),reverse=True)
    previous=[(1-a)/(1-b),1/(1-a),1/(1-b)]
    for u in u0:
        d=m.sqrt(1-u)
        A=m.sqrt(a*(u-a))
        B=m.sqrt(b*abs(u-b))
        lo=m.mpf(0)
        hi=m.pi*a/(2*h*A)
        if u>b:
            hi=min(hi,b*m.atan(d/B)/(l*B))
        for _ in range(210):
            k=(lo+hi)/2
            if u>b:
                y=B*m.tan(m.atan(d/B)-k*l*B/b)
            elif u==b:
                y=d/(1+k*l*d/b)
            else:
                t=m.tanh(k*l*B/b)
                y=B*(d+B*t)/(B+d*t)
            if k*h*A/a<m.atan(y/A):
                lo=k
            else:
                hi=k
        def transfer(s,t):
            return m.expm(k*t*m.matrix([[0,-1/s],[u-s,0]]))
        def residual(a,b,h,l):
            v=transfer(b,l)*transfer(a,h)*m.matrix([1,0])
            return v[1]-d*v[0]
        assert abs(residual(a,b,h,l))<m.mpf('1e-50')
        da,db,dh,dl=[m.diff(residual,(a,b,h,l),tuple(int(i==j) for i in range(4))) for j in range(4)]
        # At a match the transferred residual and impedance difference have
        # proportional gradients, so the common factor cancels in the ratios.
        current=[dh/dl,-da/(h*dh),-db/(l*dl)]
        assert all(v>w for v,w in zip(current,previous))
        previous=current
    print(row,'strict increase at',len(u0),'successive probes including u=b')

for r in [('0.125','0.25','0.125','1'),('0.21','0.75','0.7','0.2'),
          ('0.15','0.26','2','0.1'),('0.72','0.83','1.8','1.2')]:
    check(r)
