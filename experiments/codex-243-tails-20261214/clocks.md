# Integer clocks, including the case of large jumps

This version simplifies the centered crossing proof. It applies to any **nondecreasing positive integer** sequence F. The essential distinction is whether the quotient L is unbounded. Keep the integer recurrences and D growth assumption in `centered.md`. Write
$$
 h_n=F_{n+1}-F_n,\quad d_n=C_{n+1}-C_n,\quad
 L_n=C_n/F_n,\quad E_n=d_n-h_nL_n,\quad
 \Theta=\limsup E_n/\ell(L_n).
$$
Then $L_{n+1}-L_n=E_n/F_{n+1}$.

**Unbounded quotient.** If L is unbounded, either G is unbounded and $\Theta=+\infty$, or G stabilizes at g and $\Theta\ge g V_T/\varphi(V_T)>1$ for every sufficiently late T. In particular $\Theta\le1$ implies bounded L, with no restriction on the size or frequency of the jumps of F.

**Proof.** Fix a positive integer b dividing every sufficiently late gcd, and divide C and D by b from such a point on. In this proof write C,D,G,L,E for these rescaled variables and retain the original indexing. If $\Theta<K$ for some K > 0 then eventually
$$
 E_n\le f(L_n),\qquad f(x)=(K/b)\ell(bx).
$$
Since F ≥ 1 and $f(x)\ll_{b,K}\sqrt{1+x}$, it follows that $L_n=O_{b,K}(n^2)$.

At any late index e set $H=G_e\lceil L_e/G_e\rceil$. If $G_e>f(H)$, then at any later j including e with $L_j\le H$, we have $d_j<h_jH+G_e$. Since $G_e\mid d_j$ and $h_jH$ is a multiple of $G_e$, this forces $d_j\le h_jH$, so $L_{j+1}\le H$. The contradiction proves $G_e\le f(L_e+G_e)=O_{b,K}(\ell(L_e))$, as in the preliminary bounds of the centered note.

Now take a late N, put $M=4D_N$, and let e be the first index beyond N with $L_e\ge M$. Such an e exists. We have $L_N<D_N$, since $D_N\gg2^N$, and $L_e\le M+f(M)$. Therefore $G_e=O_{b,K}(N)$. For $B_j=C_j-M F_j$,
$$
 B_N\le-3D_N,\qquad B_e\ge0,\qquad
 B_{j+1}-B_j=h_j(L_j-M)+E_j\le f(M)\quad(N\le j<e).
$$
No upper bound on h enters this inequality. By the prime-count argument in `centered.md`, at least $N-O_{b,K}(\log N)$ distinct primes dividing $D_N$ do not divide $G_e$. Every B-value in this window avoids zero modulo all of them. If K < b, the CRT constructs a block of $r=\lceil f(M)\rceil\le (K/b)N+O_{b,K}(1)$ consecutive forbidden integers. Its period divides $D_N$, so choose its start in $[-2D_N,-D_N-1]$. For large N the entire block lies strictly between the endpoints of B. This contradicts the jump bound. We have proved $\Theta\ge b$ for every fixed such b, which disposes of unbounded G.

For stable G take b equal to the stable gcd. The late rescaled orbits are primitive, and D is the original V. As in the centered proof, start the forbidden block at 0 modulo the fixed $V_T$, cover the remaining $r\varphi(V_T)/V_T+O_T(1)$ offsets with the $N-T$ new primes, and choose the representative of the same congruence class in the negative interval above. This works whenever $K/b<V_T/\varphi(V_T)$, proving the stated inequality.

**Bounded quotient.** For bounded h, finite Θ and bounded L, the usual bounded-increment argument suffices. A modest generalization works for $h_n=o(\ell(F_n))$ when F tends to infinity. Indeed in this case
$$
 d_n\le h_n C_n/F_n+O(1)\le o(1)\ell(C_n)+O(1)
$$
uniformly. When $C_n\le\sqrt{F_n}$ the first term is bounded, and otherwise $\ell(F_n)\ll\ell(C_n)$. Under the #243 rate, bounded positive C-values recurring arbitrarily late would force eventual constancy by $C_{n+1}/C_n\to1$. If C instead tends to infinity, the last bound contradicts the unbounded-quotient result applied with the constant clock 1.

**Limit for polynomial clocks.** When $\sum 1/F_{n+1}<\infty$, finite Θ by itself bounds L, since $\sqrt{1+L_n}$ has upward increments $O(1/F_{n+1})$. In particular for $F_n=\binom{n+k-1}{k}$, k ≥ 2, the unbounded-quotient argument does not establish recurrence or irrationality. Large increments of F prevent the elementary bounded-quotient step, and the separate rising-binomial obstruction still does substantive work.
