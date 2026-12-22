# A sharp penalty for a missing decision

One might group too many records together and hope that a final Clifford nearly fixes the mistake. There is a dimension-independent error floor. It follows from a gap in the trace overlap between a Clifford and an operation obtained by passing another Clifford through a T layer.

## The error floor

Use the [fixed circuit model](model.md), including the restriction that the early gate is Clifford. Write $`d=2^n`$. For record $`s`$ define its entanglement infidelity relative to the intended circuit by

```math
e_s=1-\left|\mathrm{Tr}\left(F_s V A_{f(s)}S^s V^\dagger\right)/d\right|^2 .
```

This tests the entire logical operation on halves of maximally entangled pairs. Let $`B`$ be the exact early width. For a uniform record and $`b\lt B`$ early bits,

```math
\mathbb E_s e_s\ \ge\ (1-2^{b-B})\,\kappa,\qquad
\kappa=1-\cos^4(\pi/8)=\frac{5-2\sqrt 2}{8}.
```

For a fixed protocol some branch has $`e_s\ge\kappa`$. **One missing bit therefore costs at least 13.57% in the mean and 27.14% on the worst branch.** The constants for one missing bit are sharp. Independent randomization of protocols preserves the mean bound by conditioning on the coins. The worst-branch statement here fixes the coins first.

To see the counting argument, call a branch repairable if its residual before the final correction is Clifford. This residual has the form

```math
D A D^\dagger,\qquad A=C A_{f(s)}S^s C^\dagger .
```

Here $`A`$ is itself Clifford. By the [coset argument](model.md), the repairable records with a given message lie in a single coset, which has $`2^{n-B}`$ members. At most a fraction $`2^{b-B}`$ can be repairable. For every other record apply the trace gap below with $`W=F_s^\dagger`$.

**Equality example.** Use one wire with $`C`$ the Hadamard and $`D=T`$. Then $`B=1`$. Send nothing and do nothing early. The zero record is exact. For the one record, $`A`$ is $`\exp(-i\pi X/4)`$ up to phase. Take $`W=A`$ and apply $`W^\dagger`$ late. The normalized trace overlap is $`(1+\cos(\pi/4))/2=\cos^2(\pi/8)`$, giving equality in both bounds. Tensoring with fully corrected independent wires preserves equality at a deficit of one bit.

## Trace gap for any marked subset

Let $`D`$ act on the $`q`$ marked wires and let $`A,W`$ be arbitrary Cliffords on $`n`$ wires. If $`D A D^\dagger`$ is outside the Clifford group, then

```math
\left|\mathrm{Tr}(W^\dagger D A D^\dagger)/d\right|
\le \cos^2(\pi/8).
```

We prove this for any $`q\ge1`$. For $`q=0`$ the premise cannot occur.

### 1. Reduce the overlap to one phase average

Use the normalized Choi vector of $`A`$, with amplitudes $`A_{yx}/\sqrt d`$ on computational strings $`(x,y)`$. It is a stabilizer state because it is obtained from Bell pairs by a Clifford. Use the [stabilizer amplitude theorem of Dehaene and De Moor](../references/README.md). On its affine binary support a stabilizer state has constant amplitude modulus. Up to global phase its phases are powers of $`i`$ given by a binary linear functional and signs from a binary quadratic form. The same holds for $`W`$.

Conjugation by $`D`$ preserves the support. If the two affine supports differ, the absolute overlap is at most the size of their intersection divided by the geometric mean of their sizes. A nonempty intersection is an affine subspace, proper in at least one support, so this ratio is at most $`1/\sqrt 2`$.

For equal supports write the common support as $`a+K`$, with $`K`$ a binary linear space. Use $`z\in K`$ as the variable. The normalized trace is, up to phase, the mean of $`\omega^{f(z)}`$, where $`\omega=e^{i\pi/4}`$. Modulo eight the function $`f`$ is the marked output weight minus the marked input weight, plus the difference between the two stabilizer phase functions in eighth-turn units.

Write $`\Delta_u f(z)=f(z+u)-f(z)`$. Let $`\rho`$ retain the marked coordinates of both halves. For directions $`u,v,w\in K`$,

```math
\begin{aligned}
\Delta_w\Delta_v\Delta_u f(z)&=4\,\tau(\rho u,\rho v,\rho w)\pmod 8,\\
\tau(h,k,l)&=\sum_{j=1}^{2q} h_j k_j l_j\pmod 2 .
\end{aligned}
```

Indeed a coordinate bit contributes zero unless it flips in all three directions, when its third difference is $`\pm4`$. Its original sign and affine offset do not matter modulo eight. A linear bit with coefficient two contributes a multiple of eight. A binary quadratic with coefficient four vanishes under three differences modulo eight. This accounts for all stabilizer phases.

### 2. Rule out a single independent cubic direction

Let $`E=\rho K\subseteq\mathbb F_2^{2q}`$. The projections of $`E`$ onto either marked half are onto because a unitary has no zero row or column. In particular $`\dim E\ge q`$ and every coordinate occurs. Consider the linear map

```math
h\ \longmapsto\ \tau(h,\cdot,\cdot)\quad (h\in E).
```

Its rank must be at least two. We exclude the other cases.

**Rank zero.** The identity $`\tau(h,k,k)=h\cdot k`$ gives self-orthogonality. Thus $`\dim E=q`$ and $`E=E^\perp`$. For any $`h,k\in E`$ their coordinatewise product is orthogonal to all of $`E`$ and hence belongs to $`E`$.

A full-support binary subspace closed under coordinatewise products has a basis of disjoint support indicators. To see this, take an inclusion-minimal nonempty support. Its intersection with any other support belongs to the space, so that intersection is empty or the entire minimal support. Remove such a block by binary addition whenever present and repeat. Full support ensures the blocks cover all coordinates.

Here self-orthogonality makes each block even. With $`q`$ blocks covering $`2q`$ coordinates all have size two. Surjectivity on each half forces each pair to join an input to an output. Thus on the affine support each marked output is a distinct marked input up to a fixed flip. Equivalently $`A`$ sends the marked Z generators to signed single-site Z generators on the same set. The [Clifford criterion](compiler.md) makes the residual Clifford, contrary to the premise.

**Rank one.** Symmetry would give $`\tau(h,k,l)=\ell(h)\ell(k)\ell(l)`$ on $`E`$ for a nonzero linear functional $`\ell`$. Indeed the first argument factors through a one-dimensional quotient, and by symmetry its kernel annihilates every argument. Append $`\ell(h)`$ as a new coordinate of each word. The resulting space $`E'`$ has full support on $`2q+1`$ sites and all its triple products sum to zero.

It is self-orthogonal, of dimension at least $`q`$, hence exactly $`q`$. Its orthogonal complement is $`E'\oplus\langle\mathbf 1\rangle`$ because all words have even weight and the all-ones word has odd weight. Every coordinatewise product of two words lies in that complement and has even weight by orthogonality. Thus it lies in $`E'`$. The disjoint-indicator argument would partition an odd number of sites into even blocks. This contradiction excludes rank one.

### 3. Average the ranks of the derivatives

For $`u\in K`$ let $`r_u`$ be the binary rank of the bilinear form $`(v,w)\mapsto\tau(\rho u,\rho v,\rho w)`$ on $`K`$. Since $`\rho`$ maps onto $`E`$, the image space of these forms has dimension at least two. At most a quarter of the forms sampled by uniform $`u`$ have rank zero. At most half have rank one. Indeed each symmetric rank-one matrix over the binary field is $`a a^{\mathsf T}`$ for a nonzero column $`a`$. Two distinct such matrices sum to a rank-two matrix. If the rank-one set is nonempty, translating it by any one member gives a disjoint set of equal size.

For $`g=\Delta_u f`$, expand the square of its phase mean by taking two independent points written as $`z,z+v`$,

```math
\left|\mathbb E_z\omega^{g(z)}\right|^2
=\mathbb E_v\mathbb E_z\omega^{\Delta_v g(z)}
\le 2^{-r_u}.
```

The inner average vanishes unless $`v`$ is in the radical of the bilinear form. Outside it, translation by some $`w`$ changes the sign by the third-difference identity. The radical has fraction $`2^{-r_u}`$. One more expansion and the triangle inequality give

```math
\begin{aligned}
\left|\mathbb E_z\omega^{f(z)}\right|^2
&\le\mathbb E_u\,2^{-r_u/2}\\
&\le \frac14+\frac{1}{2\sqrt 2}+\frac18
=\cos^4(\pi/8).
\end{aligned}
```

This proves the trace gap. The [verification suite](../verification/README.md) checks the sharp one-wire example and enumerates small binary support spaces. The analytical argument applies at every width.
