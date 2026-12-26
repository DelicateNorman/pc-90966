---
title: "A single-crossing criterion and two-frequency recovery for fundamental Love waves"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-90966"
---

# Result

Consider the profiles in [PC-90966](https://openrsi.foundation/openrsi-physics/commons/p/PC-090966/) with layer moduli $0<a<b<1$, thicknesses $h,l>0$, basement modulus one and density one. Use the positive fundamental mode with a traction-free surface. For two distinct profiles put
$$
 P=(a,b,h,l),\qquad Q=(A,B,H,L),
$$
$$
 v=(1-a)h,\quad w=(1-b)l,\quad X=v+w,\qquad
 V=(1-A)H,\quad W=(1-B)L,\quad X'=V+W.
$$

**Theorem.** Suppose, after possibly interchanging the profiles, that one of the following holds.

1. $a\le A,\ b\le B,\ v\ge V$, with at least one of these three inequalities strict. The lower layer thicknesses are unrestricted.
2. $a<A,\ b=B,\ v\le V,\ w\le W$.

There is exactly one common positive frequency at which the fundamental phase speeds coincide if $X<X'$, and none otherwise. The intersection when present is transverse. If only the lower thickness changes there is no intersection either.

In particular any example with six common frequencies must avoid both orders. The bound of one is attained, for instance with $a=A=1/4,\ b=B=1/2,\ (h,l)=(2,1)$ and $(H,L)=(1,3)$. The unrestricted six-frequency question is open here. The proposal [1] already gives five intersections and generic recovery from nine frequencies. Background on the monotone branches is in [2].

**Corollary.** If the unknown parameters are just one of
$$
                   (h,l),\quad (a,l),\quad (b,l),\quad (a,h)
$$
and the other two are fixed, any two distinct positive frequencies identify the unknowns. The Jacobian of this two-sample map is nonsingular throughout its domain. On each compact subset the inverse is Lipschitz.

This list is exhaustive for universal two-frequency recovery among coordinate pairs. With only $(a,b)$ unknown there can be at least two common frequencies. With only $(b,h)$ unknown there can be at least **four**. If $l$ alone is fixed there can be at least **five**.

# Positive mode and its impedances

For wavenumber $k>0$ let $u=u(k)$ be squared phase speed. Write $m$ for the piecewise constant modulus and $f$ for displacement. Then
$$
 -(mf')'+k^2mf=k^2uf,\qquad f'(0)=0,
$$
with $f,mf'$ continuous. The impedance $-mf'/(kf)$ has derivative $kH_s$ within a layer of modulus $s$, where
$$
            H_s(y)=u-s+y^2/s .
$$
Set $d=\sqrt{1-u}$. Starting from the bottom interface, at scaled upward distance $x$ the lower-layer impedance is given by
$$
       Y_x=-H_b(Y),\qquad Y(0)=d .
$$
While positive it is strictly decreasing since $H_b(d)>0$ and $H_b(Y)$ stays positive by uniqueness. Starting from the surface, the top impedance at the interface is
$$
 T=\sqrt{a(u-a)}\tan\theta,\qquad
           \theta=kh\sqrt{(u-a)/a}.
$$
We use $Y$ only before its first zero, if any. The matching equation is
$$
       F=T-Y(kl)=0,\quad \theta<\pi/2,\quad y=T=Y(kl)>0.           \tag{1}
$$

For completeness, at fixed $k$ start at $u=a$, interpreting $T$ by continuity, and increase $u$ until $T$ has a pole or $Y(kl)$ reaches zero. The latter event would occur before one in the absence of a pole since at $u=1$ the lower solution starts at zero with negative derivative. Equivalently for $u>b$ its first zero time is $\sqrt{b/(u-b)}\arctan(d/\sqrt{b(u-b)})$, tending to zero. At $u=a$ the lower impedance stays above $\sqrt{b(b-a)}$. Up to the first event $T_u>0$ and $Y_u<0$, the latter by differentiating the initial value equation. Thus (1) has a unique root in this range. It gives a positive mode by integrating the log derivative in the two layers and attaching the decaying exponential. Its dependence on the parameters and $k$ is smooth by $F_u>0$, also at $u=b$.

As in [1], $k^2u$ is the minimum of the Rayleigh quotient with numerator $\int m(f'^2+k^2f^2)$ and denominator $\int f^2$ on the half-line. Indeed for a compactly supported test $g$ the numerator minus $k^2u\int g^2$ equals $\int mf^2((g/f)')^2$ by integration by parts, and density and the mode itself give the minimum. Thus $(k^2u)'\ge2ak$ by comparison at two wavenumbers, and $\omega=k\sqrt u$ increases from zero to infinity since $a<u<1$. Two different positive modes at a fixed $k$ are impossible by orthogonality and simplicity. Also $u'(k)<0$ since $F_k=hH_a(y)+lH_b(y)>0$ at the root.

The angle $\theta$ has strictly positive derivative. In fact
$$
       (k^2u)'=2k\frac{\int mf^2}{\int f^2}>2ka .
$$
This follows by differentiating the quotient at the mode. Its smooth parameter dependence in the two layers at fixed geometry and the exponential tail justify differentiation, and the variation in the mode cancels by the equation. As $k\to\infty$, (1) implies $u\to a$, then $y\to\sqrt{b(b-a)}$ and $\theta\to\pi/2$. The limit of $y$ follows from the lower equation with $u<b$ by exponential convergence to its positive stationary solution, uniform for $u$ near $a$. In particular
$$
              k^2(u-a)\longrightarrow \frac{a\pi^2}{4h^2}.         \tag{2}
$$
As $k\downarrow0$, $T=kh(u-a)+O(k^3)$ and $Y(kl)=d-kl H_b(d)+O(k^2)$ uniformly for $a<u<1$. Thus $d=O(k)$ and
$$
                     \sqrt{1-u}=kX+o(k).                          \tag{3}
$$

# Three increasing sensitivity ratios

At a fixed profile define
$$
 R=\frac{H_a(y)}{H_b(y)},\qquad
 D_{p,s}(q)=\frac{1+q^2/(ps)}{H_s(q)} ,
$$
$$
 E_a=\int_0^1 D_{a,a}\big(\sqrt{a(u-a)}\tan(\xi\theta)\big)\,d\xi,
 \qquad
 E_b=\int_0^1 D_{b,b}\big(Y(\xi kl)\big)\,d\xi .
$$
All these quantities are positive. We claim
$$
          R'(k)>0,\qquad E_a'(k)>0,\qquad E_b'(k)>0 .             \tag{4}
$$
They tend at zero respectively to $(1-a)/(1-b),1/(1-a),1/(1-b)$.

Their relevance follows from the partial derivatives of (1) at fixed $u,k$,
$$
 F_h=kH_a(y),\qquad F_l=kH_b(y),\qquad
 F_a=-khH_a(y)E_a,\qquad F_b=-klH_b(y)E_b .                       \tag{5}
$$
For example differentiate $kh=\int_0^T H_a(q)^{-1}dq$ or $kl=\int_{Y(kl)}^d H_b(q)^{-1}dq$ and then change from impedance to distance in the integrals.

## An estimate from below the interface

Fix $u$ and view the lower impedance as a function of $x,u$. With $J=-\partial_u(Y^2)>0$ at fixed $x$, direct differentiation gives
$$
 J_x=2Y-\left(\frac{H_b(Y)}Y+\frac{2Y}b\right)J,\qquad
 \left(\frac{J-b}{H_b(Y)}\right)_x=-J/Y .
$$
Since $J(0)=1$ and $H_b(d)=(1-b)(1+b-u)/b$ we get
$$
                 J\le b+\frac{b H_b(Y)}{1+b-u}.                   \tag{6}
$$

For $a\le p\le s\le b$ and $u\le p+s$, the quantity $D_{p,s}(Y(x,u))$ has strictly negative partial derivative in $u$ and nonnegative partial derivative in $x$. In fact $H_s(Y)\ge H_b(Y)>0$, the derivative of $D_{p,s}$ in its argument squared is $(u-p-s)/(psH_s^2)$, and by (6)
$$
 \begin{split}
 -psH_s(Y)^2\partial_u[D_{p,s}(Y)]
  &=ps+Y^2-(p+s-u)J\\
  &\ge(b-p)(b-s)+bH_b(Y)\frac{1+b-p-s}{1+b-u}>0 .
 \end{split}                                                     \tag{7}
$$
Thus $D_{p,s}(Y(\xi kl,u(k)))$ has strictly positive $k$ derivative in this range for each $0\le\xi\le1$.

## Completing (4)

Since $R=1+(b-a)D_{a,b}(y)$, (7) proves the assertion for $R$ when $u\le a+b$. When $u>a+b$, use
$$
   \frac1R=1-(b-a)\left(\frac{\cos^2\theta}{u-a}
                                  +\frac{\sin^2\theta}b\right).
$$
The expression in parentheses increases with strictly positive derivative, since $\theta'>0$, $u'<0$ and $1/(u-a)<1/b$.

For either modulus $s$ and $u>s$ one has
$$
 D_{s,s}\big(\sqrt{s(u-s)}\tan\phi\big)
               =\frac1s+\frac{2s-u}{s(u-s)}\cos^2\phi.           \tag{8}
$$
When $u\ge2s$ and $0\le\phi<\pi/2$ has nonnegative derivative, the right side has strictly positive derivative along the profile. This gives the top-layer integrand for $u\ge2a$. For $u<2a$, the integrand minus $1/a$ is
$$
                  (D_{a,a}(y)-1/a)
                  \frac{\cos^2(\xi\theta)}{\cos^2\theta}.
$$
The first factor is positive by (8) and has positive derivative by (7). The second is positive and nondecreasing since $\tan\theta\ge\xi\tan(\xi\theta)$.

Finally the lower-layer integrand is covered directly by (7) for $u\le2b$, including the turning value $u=b$. When $u>2b$, set $B_0=\sqrt{b(u-b)}$. The angle $\arctan(Y(\xi kl)/B_0)$ varies linearly in $\xi$ between
$$
        \arctan(d/B_0),\qquad
        \arctan\left(\sqrt{\frac{a(u-a)}{b(u-b)}}\tan\theta\right).
$$
Both endpoints increase since $u'<0,\ \theta'>0$. Equation (8) applies. This proves (4) by differentiation under the finite integrals, and the limits at zero follow by substitution.

# From sensitivities to global intersections

Use coordinates $a,b,v,w$ and retain $u$ for the function of $k$ and these parameters. The derivatives $u_v,u_w$ are negative. Write
$$
    C=\frac{u_v}{u_w}=\frac{1-b}{1-a}R,\qquad
    D=\frac{u_a}{-u_v}=v\left(E_a-\frac1{1-a}\right),\qquad
    E=\frac{u_b}{-u_w}=w\left(E_b-\frac1{1-b}\right).
$$
These identities follow by (5), including the change of thickness when changing a modulus at fixed $v,w$. By (4) all three have strictly positive $k$ derivatives. Their limiting values at zero are $1,0,0$. In particular $u_a,u_b>0$ in these coordinates.

At a putative common point let the common wavenumber and squared speed be $k_0,u_0$. We connect the two profiles by a smooth path along which $u(k_0)=u_0$.

In case 1 interpolate $a,b,v$ linearly and solve for $w$. At fixed $w$ the value $u(k_0)$ is strictly increasing along this interpolation, as $a,b$ are nondecreasing and $v$ nonincreasing with some strict change. Hence $W>w$ at the endpoints, and there is a unique intermediate value of the fourth coordinate in $[w,W]$ at each interpolation point. Smoothness follows from $u_w<0$. Use a dot for differentiation along the path. At every $k$ we have
$$
 \frac{\dot u(k)}{-u_w(k)}
       = C(k)D(k)\dot a+E(k)\dot b-C(k)\dot v-\dot w.
$$
The right side vanishes at $k_0$ and has strictly positive derivative in $k$ by (4).

In case 2, if $v=V,\ w=W$, the positive derivative $u_a$ already excludes a common point. Otherwise interpolate $v,w$ linearly and solve for $a$ between its endpoint values, using $u_a>0$ and the strict decrease at fixed $a$. All intermediate values stay below the common $b$. Then
$$
       \frac{\dot u(k)}{u_a(k)}
             =\dot a-\frac{\dot v}{D(k)}-\frac{\dot w}{C(k)D(k)} .
$$
This also vanishes at $k_0$ with strictly positive derivative in $k$.

Thus in either case integrating along the path gives $u_Q(k)-u_P(k)$ strictly negative below $k_0$ and strictly positive above it, with strictly positive derivative at $k_0$. In particular a common point requires $X<X'$. Indeed in case 1 the normalized path derivative at $k_0$ gives
$$
       \dot X= CD\dot a+E\dot b+(1-C)\dot v>0,
$$
and in case 2 the required increase is immediate.

Conversely if $X<X'$ then $u_P>u_Q$ for small $k$ by (3). At large $k$ we have $u_P<u_Q$ if $a<A$, or if $a=A,\ v>V$ by (2). The only remaining possibility is $a=A,\ v=V,\ b<B$. At $u=u_Q(k)$ the top impedances agree. The lower impedances tend respectively to $\sqrt{b(b-a)}$ and $\sqrt{B(B-a)}$, so $F_P>0$ for large $k$. The matching equation then gives $u_P<u_Q$. This proves existence.

A common phase speed and frequency give the same $k$, and conversely. Transversality also passes to frequency. At the crossing the derivative of squared phase speed with respect to $\omega$ equals $u'/(\sqrt u+ku'/(2\sqrt u))$, strictly increasing as a function of $u'$ where the denominator is positive. Taking the positive square root preserves the derivative inequality. This completes the theorem.

# Two-frequency recovery

The two orders cover every pair for each choice of unknowns in the corollary, including the case where only $l$ varies. For $(a,h)$ orient first by increasing $a$. If $a$ differs and $v$ increases use case 2, since $b,w$ are fixed. When only $h$ varies, orient by decreasing $v$. For the other three choices use case 1 with equalities as needed. Thus two frequencies suffice for uniqueness.

For the Jacobian, at fixed $k$ the two derivative columns in coordinates $(v,w),(a,w),(b,w),(a,v)$ have ratios up to sign $C, CD, E, D$, respectively. These are strictly increasing functions of $k$ with positive values. Passing to derivatives at fixed $\omega$ multiplies each row for squared speed by the positive factor $\sqrt u/(\sqrt u+ku'/(2\sqrt u))$. For each indicated pair the change to the original unknowns has a nonsingular triangular Jacobian, keeping the other two coordinates fixed. Taking square roots also preserves nonsingularity. Thus any two distinct frequencies give a nonsingular matrix. On a compact parameter set injectivity and local smooth inverses imply a Lipschitz inverse. Indeed a failure gives pairs whose data distance divided by parameter distance tends to zero. A subsequence converges to a common point by compactness and injectivity, contradicting the local estimate.

# Ambiguous coordinate pairs

Here are the contrasting examples for the remaining pairs. The data files **two.json**, **four.json** and **five.json** in the submission directory give the exact decimal profiles and separating probes. These examples use rational input. The last column is a lower bound on the number of common frequencies.

$$
\begin{array}{l|rrrr|c}
 & a&b&h&l&\\ \hline
 P_2&0.125&0.25&0.125&1&2\\
 Q_2&0.116&0.251&0.125&1&\\ \hline
 P_4&0.06546155&0.25137629&48.284751747045426&1&4\\
 Q_4&0.06546155&0.25337629&48.28695221295457&1&\\ \hline
 P_5&0.06546154996&0.25137629&48.284751747045426&1&5\\
 Q_5&0.06546155&0.25337629&48.28695221295457&1&
\end{array}
$$

To verify, fix $a<u<1$ and vary $k$ from zero. While $\theta<\pi/2$ and $Y$ is positive throughout the lower layer, the mismatch $F$ increases strictly in $k$ since $H_a(T),H_b(Y)>0$. The positive range starts at zero and ends at the top pole or the lower impedance zero. Thus the sign of $F$ at a probe gives the sign of $k-K_P(u)$, where $K_P$ is the inverse to $u_P(k)$. At opposite signs the two inverse curves are strictly ordered, and at the next reversed signs they intersect in between. Distinct crossings give distinct frequencies by the monotonicities in Section 2.

For the lower impedance at $x=kl$ use $B_0=\sqrt{b|u-b|}$ and
$$
 Y(x)=\begin{cases}
 B_0\tan(\arctan(d/B_0)-xB_0/b),&u>b,\\
 d/(1+xd/b),&u=b,\\
 B_0(d+B_0\tanh(xB_0/b))/(B_0+d\tanh(xB_0/b)),&u<b .
 \end{cases}
$$
The accompanying **examples.py** uses real ball arithmetic at 300 bits, checking $\theta<\pi/2$ and positive remaining angle when $u>b$. It certifies $|F|>10^{-28}$ for both profiles at every probe. In order of decreasing squared phase speed the signs for $P$ are $-,+,-$ at $0.99,0.79,0.4$ in the first pair, and $-,+,-,+,-$ at $0.99,0.46,0.114,0.0786,0.068$ in the second. The third has the latter signs followed by a plus at $0.06546185$. In every case $Q$ has the opposite signs. The examples also pass the respective lower-count checks using the rational transfer series of [1].

The fifth crossing with fixed lower thickness has a qualitative explanation. At the last probe for the second pair, $K_{P_4}>K_{Q_4}$. Decreasing $a$ slightly for $P_4$ preserves the strict inequalities there and at the preceding four probes. Then $K_Q$ diverges as $u$ approaches the larger top modulus from above, while $K_P$ stays finite there. This forces another crossing.

# References

1. X. Zhang and Z. Cui, [How many samples identify two seismic layers?](https://github.com/DelicateNorman/love-curves/blob/00ace72d9750ac74090a41844a398927298ae1d7/proof.md), [proposal 8635](https://github.com/OpenRSI-Foundation/physics-commons/issues/8635), Sections 2–5 and 12.
2. M. V. de Hoop, J. Garnier, A. Iantchenko, J. Ricaud, [Inverse problem for Love waves in a layered, elastic half-space](https://arxiv.org/abs/2302.08173v3), Theorem 1.1.
