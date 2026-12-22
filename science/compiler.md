# Compile the minimum early message

The [coset theorem](model.md) reduces the timing question to a binary space $`H`$. Here we compute that space directly from a Clifford circuit. Every constraint either fixes one difference bit at zero or forces two difference bits to agree. This gives a compiler based on connected components, with no enumeration of measurement records.

## The result, including partial layers

Let $`J`$ be the specified output wires receiving $`T`$, set $`q=|J|`$ and take

```math
D=\prod_{j\in J}T_j,\qquad V=DC,\qquad
H=\{\delta\in\mathbb F_2^n:VS^\delta V^\dagger\text{ is Clifford}\}.
```

The full layer has $`q=n`$. The coset theorem still applies since conjugation by this $`V`$ takes every Pauli to a Clifford. All $`n`$ input bits remain available as possible pending corrections.

Propagate the input $`Z`$ generators through $`C`$. Write

```math
P_i=C Z_i C^\dagger,\qquad
U_j=\{i:P_i\text{ has } X\text{ or }Y\text{ at }j\}
\quad(j\in J).
```

Call an input **active** if it belongs to at least one $`U_j`$. Let $`m`$ be the size of their union. These are exactly the bits that, on their own, cannot wait. An input can be active even if its own wire receives no $`T`$.

The minimum early width $`B=n-\dim H`$ obeys the sharp bounds

```math
m-\min\{\lfloor m/2\rfloor,\lfloor q/2\rfloor\}
\ \le\ B\ \le\ m.
```

In particular a full layer needs at least $`\lceil m/2\rceil`$ bits. Each bit saved relative to $`m`$ needs at least two active inputs and two distinct outputs in the next $`T`$ layer.

## Which Cliffords pass through the layer?

**Criterion.** For any Clifford $`A`$, the unitary $`DAD^\dagger`$ is Clifford exactly when there is a permutation $`\pi`$ of $`J`$ with

```math
A Z_j A^\dagger=\pm Z_{\pi(j)}\qquad(j\in J).
```

There is no separate test on unmarked generators.

**Sufficiency.** Up to phase $`T_j=\exp(-i\pi Z_j/8)`$. In the product $`D(AD^\dagger A^\dagger)`$, the rotation at each marked site either cancels or doubles, depending on its sign. The product is a collection of single-qubit $`S`$ gates up to phase. Multiplying by $`A`$ on the right gives a Clifford.

**Necessity.** Fix $`j\in J`$, and write $`L=DAD^\dagger`$, $`Q=A Z_j A^\dagger`$ and $`R=A X_j A^\dagger`$. If $`Q`$ has an $`X`$ or $`Y`$ on any marked site, then $`L Z_j L^\dagger=D Q D^\dagger`$ is a non-Pauli Clifford. Indeed conjugating such a factor by $`T`$ gives a Clifford that is a superposition of two distinct Paulis, and the tensor-product terms remain distinct. This case is impossible if $`L`$ is Clifford.

So $`Q`$ commutes with $`D`$, but it may still contain arbitrary Pauli factors on unmarked sites. Let $`F`$ be the marked sites where $`R`$ has an $`X`$ or $`Y`$. Since $`T^\dagger X T=e^{i\pi Z/4}X`$, we have

```math
L X_j L^\dagger
=e^{i\pi Q/4}
\left(\prod_{\ell\in F}e^{-i\pi Z_\ell/4}\right)R.
```

This expression is a Clifford. If $`Q`$ has weight at least two, take a Pauli on one site of its support anticommuting with the local factor of $`Q`$. Conjugation of this test Pauli by the displayed expression acts first by $`R`$ and the single-site rotations. These preserve its support and anticommutation with $`Q`$. The last quarter-turn multiplies it by $`Q`$ up to phase, adding support at another site. Conjugation by a Pauli cannot do that. Thus the expression is a non-Pauli Clifford in this case too.

If $`Q`$ has weight one on an unmarked site, use the same test there. No marked rotation acts on that site, and the quarter-turn changes its Pauli label even ignoring signs. Again the expression cannot be a Pauli. The only remaining possibility is a signed single-site $`Z`$ on a marked site. The images of distinct generators are independent, so the resulting assignment on $`J`$ is a permutation. This proves the criterion. The [robustness bound](robustness.md) quantifies how far a failed test puts the operation from any Clifford.

## From the criterion to pins and ties

Take $`A=C S^\delta C^\dagger`$. Up to phase it is a product of commuting quarter-turns about the $`P_i`$. Each turn whose axis anticommutes with $`Z_j`$ multiplies its Pauli label by that axis. The other axes commute with the factors already collected. Ignoring signs, this gives

```math
A Z_j A^\dagger\ \sim\ Z_j R_{U_j},\qquad
R_U=\prod_{i\in U:\,\delta_i=1}P_i .
```

Here $`\sim`$ means equality up to phase. The $`P_i`$ are independent modulo phases because the input $`Z_i`$ are. Consequently a singleton difference on an active input fails the criterion. For some marked $`j`$ the product is a single $`P_i`$ with $`X`$ or $`Y`$ at $`j`$, so the image cannot be a signed single-site $`Z`$. An inactive singleton changes none of the tested generators.

Group **only marked sites** having identical $`U_j`$. Within each group the product $`R_U`$ is the same. If it is nonidentity for an allowed difference, a site $`j`$ must map to another marked site $`k`$ and $`R_U\sim Z_j Z_k`$. This product commutes with every $`P_i`$, hence $`U_j=U_k`$. A third member would acquire the same two extra factors, producing a weight-three image. Therefore a nontrivial group action can only exchange a pair.

Use the following rules, imposing the equations from **every** group together.

1. For any group other than a pair, pin $`\delta_i=0`$ for each $`i\in U`$. Independence makes this equivalent to $`R_U\sim I`$.
2. For a pair $`j,k`$, solve $`\prod_i P_i^{d_i}\sim Z_j Z_k`$ in binary Pauli coordinates. There is at most one solution $`d`$. If none exists or its support extends outside $`U`$, pin all bits of $`U`$.
3. Otherwise pin the bits in $`U\setminus\mathrm{supp}(d)`$ and tie all bits in $`\mathrm{supp}(d)`$ together. The restriction to $`U`$ can then be zero or the restriction of $`d`$.

These tests suffice because they implement only identities and disjoint exchanges of marked generators. For a valid pair the support of $`d`$ has positive **even** size. Each selected $`P_i`$ anticommutes with $`Z_j`$, while their product commutes with $`Z_j`$.

## Emit the parities

Make one vertex per input. Join tied bits by edges and mark every pinned vertex. A connected component touching a pin has only the zero difference. Every other component contributes one independent difference, constant on its vertices. Inactive vertices are isolated and free.

Let $`g`$ count the free components on active inputs. Then

```math
\dim H=n-m+g,\qquad B=m-g .
```

For the actual record $`s`$, send the following bits.

- Send every $`s_i`$ in a pinned component.
- For a free component choose a root $`h`$ and send $`s_i\oplus s_h`$ for every other vertex $`i`$ there. An isolated free vertex sends nothing.

Two records give the same message exactly when their difference belongs to $`H`$. Setting each free root to zero and filling in the transmitted values gives a representative $`r`$. Apply $`S^{-r}`$ before $`V`$. After the record arrives, invert $`V S^{s-r} V^\dagger`$ using the actual integer exponents, including any signs. Binary arithmetic suffices to decide membership, but dropping a residual $`Z`$ when implementing the final gate could change the output.

Each free active component contains a tie from a valid pair, hence at least two inputs. Each pair supplies at most one connected set of ties. Thus $`g\le\min\{\lfloor m/2\rfloor,\lfloor q/2\rfloor\}`$, proving the width bounds.

**Cost.** With the $`P_i`$ supplied as binary labels, one elimination on their $`2n`$ coordinates and at most $`n/2`$ pair queries cost $`O(n^3)`$ bit operations and $`O(n^2)`$ working bits by dense linear algebra. With both forward and inverse Clifford tableaus, the pair query simply reads $`C^\dagger Z_j Z_k C`$ by adding two labels, then tests for a pure $`Z`$ string. Sorting the $`q`$ membership vectors by binary radix sort, scanning the groups and finding graph components then take $`O(n^2)`$ elementary operations on a standard word RAM. These costs concern the offline parity compiler. Evaluating its output checks and forming the representative from a decoded record take $`O(n)`$ bit operations. The cost of decoding a syndrome stream is a [separate question](deadline.md).

## Sharp examples

On two wires choose $`C`$ sending $`Z_1,Z_2`$ to $`XX,YY`$. For example apply a Hadamard on wire 1, a CNOT from 1 to 2, then $`e^{-i\pi X/4}`$ on each wire. The two marked sites have identical sets $`\{1,2\}`$. The product of the axes equals $`-Z_{1}Z_{2}`$, so the only early bit is $`s_1\oplus s_2`$. The joint quarter-turn is $`\exp[-i\pi(XX+YY)/4]`$ up to phase. It exchanges $`01`$ and $`10`$ with the phase $`-i`$, commuting with the full two-wire $`T`$ layer.

For a full layer take independent copies of the pair on $`2\lfloor m/2\rfloor`$ wires. If $`m`$ is odd, apply a Hadamard to one further active wire. Its singleton group pins the last bit. Leave inactive wires untouched. This attains $`\lceil m/2\rceil`$. Hadamards on all active wires instead attain $`m`$.

For a partial layer with $`q\ge1`$, the upper limit $`m`$ is also attainable for any $`1\le m\le n`$. Apply a Hadamard on one marked wire and precede it by CNOTs from that wire to $`m-1`$ other wires. Every chosen target's $`Z`$ image gains the same $`X`$ at the marked control. A single nonempty marked group pins all $`m`$ bits.

For the lower limit take $`g=\min\{\lfloor m/2\rfloor,\lfloor q/2\rfloor\}`$ disjoint pairs on marked wires. When $`g=0`$ the two limits agree. Otherwise precede the pair circuits by CNOTs from the first wire of the first pair to $`m-2g`$ additional wires, leaving the additional wires otherwise untouched. Each new target's $`Z`$ image gains the first pair's $`XX`$ factor. The original pair axes stay unchanged. The group of the first pair now contains additional input indices in its common set, but its unique exchange still uses just the first two inputs. Thus it pins all the additional bits and preserves the original tie. Each pair saves one bit. The case $`m=0`$ uses the identity, and $`q=0`$ forces $`m=0`$.

## When should a compiler expect a saving?

If $`B\lt m`$, some pair of marked sites must satisfy $`C^\dagger Z_j Z_k C\sim Z^d`$ for a nonzero $`d`$. For a uniformly random Clifford, a fixed nonidentity Pauli is mapped uniformly to the nonidentity Pauli labels. Indeed local Cliffords change each nonidentity factor to $`Z`$, and CNOTs and swaps can reduce any nonempty $`Z`$ string to $`Z_1`$. Transitivity and uniform group sampling give equal probabilities. Of the $`4^n-1`$ possible labels, $`2^n-1`$ are pure $`Z`$ strings. A union bound gives

```math
\Pr_C(B\lt m)\le\frac{\binom q2}{2^n+1}.
```

This is a necessary-event bound. A particular pair must also satisfy the support test and survive the other groups' pins. Uniform Clifford sampling therefore predicts rare savings at large width. Structured circuits can attain the opposite extreme. The [verification guide](../verification/README.md) explains the finite checks.

## Emit the late Clifford with its signs

The binary equations specify which branches can share an early operation. Implementing the late correction also requires signed Pauli axes. Let $`t_i=s_i-r_i`$ as an **integer** and set

```math
A=C S^{s-r} C^\dagger
\ \sim\ \prod_i \exp(-i\pi t_i P_i/4).
```

For each marked $`j`$ propagate $`Z_j`$ through these commuting turns. If $`t_i\ne0`$ and the current Pauli anticommutes with $`P_i`$, multiply it on the left by $`-i t_i P_i`$. Otherwise keep it. Record the set $`N`$ of output sites where the resulting signed permutation has a minus sign. The criterion gives

```math
D A D^\dagger\ \sim\ \left(\prod_{j\in N} S_j\right)A .
```

To undo this byproduct, apply $`S^\dagger`$ on $`N`$ first, then apply the inverse turns $`\exp(+i\pi t_i P_i/4)`$. The latter commute and are Clifford gates even when the axes have large support. This is the ordered prescription returned by [the implementation](../feedforward.py). Physical synthesis of a many-wire Pauli rotation is a separate cost.
