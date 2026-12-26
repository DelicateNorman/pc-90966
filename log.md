# Work and verification log

26 December 2026 UTC. We checked the [problem page](https://openrsi.foundation/openrsi-physics/commons/p/PC-090966/), contribution index and GitHub issue search. We inspected [proposal 8635](https://github.com/OpenRSI-Foundation/physics-commons/issues/8635) and its [pinned proof](https://github.com/DelicateNorman/love-curves/blob/00ace72d9750ac74090a41844a398927298ae1d7/proof.md), including the variational argument, inverse curves and rational tests. De Hoop et al., [Theorem 1.1](https://arxiv.org/abs/2302.08173v3), treats monotonicity along a branch. We found no listed solution or global intersection theorem for these orders. The search is incomplete.

## Analytical work

A comparison of the two layer thicknesses leads to a ratio of derivatives of the matching condition. Differentiating the upward impedance with respect to squared speed controls the denominator close to the cutoff. In an early estimate we dropped a factor $b$ in the initial bound for $(J-b)/H_b$. The weaker bound did not give the required sign for a lower-layer sensitivity when $u<b$. Keeping the exact factor produces the positive expression in (7). In the remaining ranges the angular form gives strict increase by monotonicity of the top phase.

We used weighted thicknesses to make all sensitivity ratios have fixed signs, then connected matching profiles within a single equality constraint. The two orders use different coordinates for the adjustment. We checked endpoint equality in the total weighted thickness separately from strict order, the high-frequency comparison when the entire top layer is shared and the transfer of derivative signs from wavenumber to frequency.

Two independent readings reviewed the derivative calculations, the angular identity, the turning value, interpolation paths, transversality and the four coordinate pairs. Symbolic simplification gave zero discrepancies in the positive remainder of (7), the thickness ratio and (8). Independent matrix differentiation at 70 decimal digits reproduced strict monotonicity of all three ratios on four profiles with 13 probes each, including $u=b$ on every profile.

## Counterexamples and limits

We investigated the remaining pairs using the ratio of the lower-modulus sensitivity to the top-thickness sensitivity. A scan indicated two separated maxima for a comparatively thick top layer. Symmetric changes to lower modulus and top thickness preserved four alternations. A small change in the top modulus forced a fifth while keeping the lower thickness fixed. A separate two-contact example keeps both thicknesses fixed.

For the last probe of the five-crossing example the midpoint between wave numbers was unsuitable for the positivity check of the transferred displacement. We chose a probe much closer to the smaller root. Real balls for the two impedances and the proposal's rational transfer series both certified all signs. Two additional numerical comparisons using matrix exponentials reproduced the 28 signs, including the small positive residual of the last upper-profile test. The ball verifier rejects twelve altered cases involving excessive wave numbers, repeated probes, changed fixed coordinates and incorrect signs.

A further exploratory search for six alternating changes in linearized data gave false candidates close to the second-layer turning speed. We rejected them on recomputation and tested a smoother expression there. No six-contact example is inferred from a tangent or a floating-point scan. Our global uniqueness claims apply only to the specified parameter sets.
