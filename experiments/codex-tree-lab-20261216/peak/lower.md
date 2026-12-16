# Counting who blocks a vertex

Let $A$ be an independent set in a rooted forest and put $B=V\setminus A$. We prove that the mean size $\mu$ of a uniform independent set is at least $943|A|/2000$. Taking a maximum $A$ gives the [peak bound](README.md). Our starting point is the familiar mixture obtained by exposing the set outside $A$, as in [Li, Vallier and Zhang, §2](https://arxiv.org/pdf/2610.07943#page=3).

Write $U$ for the chosen vertices in $B$. The weight of an independent $U\subset B$ is proportional to $2^{-M}$, where $M=|N(U)\cap A|$. Each of the remaining $|A|-M$ vertices of $A$ is independently chosen with probability $1/2$. It suffices to show

$$
 E[M-2|U|]\le c|A|,\qquad c=0.057.
$$

Every decimal in this argument denotes an exact rational.

## Assign the blocked vertices

Call $v\in A$ free below if none of its children is in $U$. Put $Y_v=0$ in that case and $Y_v=1$ otherwise. For $b\in B$ let $m_b$ be its number of children in $A$, $x_b$ the number of these free below, and $I_b$ its indicator of belonging to $U$. Then

$$
 M=\sum_{v\in A}Y_v+\sum_{b\in B} I_b x_b,\qquad
 \sum_{v\in A}Y_v+\sum_{b\in B}x_b\le |A|.
$$

Indeed if a vertex in $A$ is free below, only its parent can block it. The possible slack on the right comes from roots. It is enough to prove nonpositive expectation of

$$
 (1-c)\sum_{v\in A}Y_v+\sum_{b\in B}\big(I_b(x_b-2)-c x_b\big).
$$

The parent and child terms are correlated. We redistribute a small part of the charge to pay for occurrences where several vertices in $B$ can block the same vertex in $A$.

## A transfer with zero total

Set $\phi_1=0.329$, $\phi_3=0.059$, and all other $\phi_x=0$. For each $b\in U$ add $x_b\phi_{x_b}$ to its term, and subtract the same total among its children in $A$. For $m=m_b$ and $x=x_b$ use the following amounts **per child**. A negative amount is allowed.

| case | free below | other |
|---|---:|---:|
| $x=1,m=1$ | $\phi_1$ | — |
| $x=1,m\ge2$ | $\phi_1-0.208$ | $0.208/(m-1)$ |
| $x=2,m=2$ | 0 | — |
| $x=2,m\ge3$ | $h_m$ | $-2h_m/(m-2)$ |
| $x=3$ | $\phi_3$ | 0 |
| remaining cases | 0 | 0 |

Here $h_3=0.026$ and $h_m=0.067$ for $m\ge4$. Multiplying the columns by $x$ and $m-x$ verifies cancellation in each row.

Group each vertex $v\in A$ with its children in $B$, including any amount subtracted at $v$ and the amounts added to its children. A vertex of $B$ whose parent is absent or also in $B$ has its own single term. We show that each group's expectation is nonpositive.

## Conditioning a group

First take a single $b\in B$ not grouped with any $v$. Condition on the rest of $U$. Either $b$ is forced vacant or it is present with probability $p_{x_b}$ where $p_x=1/(1+2^x)$. Indeed there is no parent in $A$ and the new blocked vertices number $x_b$. Its expected term is nonpositive since

$$
 \max(0,a_x)\le c x,\qquad a_x=(x-2+x\phi_x)p_x .
$$

Check $x=0,1,2,3$ directly. For $x\ge4$ the numerator is $x-2$, and the value decreases from $2/17$.

Now take $v\in A$. Condition on all indicators in $B$ **except** those of its children and its parent, when present. Call a neighbor active if it is not forced vacant by a selected vertex in $B$ under this conditioning. Distinct neighbors have no edges to one another and share no other neighbors in $A$, because the graph is a forest. The statuses of their other neighbors in $A$ as already blocked or available are determined by the conditioning.

List the active children as $b_i$ and write $x_i=x_{b_i}$. Inactive children only add nonpositive terms and can be dropped. Conditional on $v$ itself vacant, the active children in $B$ are independently occupied with probabilities $p_{x_i}$. Indeed when $v$ is unavailable for selection, each child costs a factor $2^{-x_i}$ if selected. The parent, if active, is independently occupied with probability $u=1/(1+2^s)$ where $s$ is its number of other available neighbors in $A$. If $j$ of its other children in $A$ are free below, $s\ge j$ and $u\le1/(1+2^j)$. Set $u=0$ for a missing or inactive parent.

Define $K=\sum_i x_i$, $z=\prod_i(1-p_{x_i})$ and $t=\Pr(v\text{ vacant}\mid\text{conditioning})$. The odds of choosing $v$ are the probability, given vacancy, that all neighbors are absent, namely $(1-u)z$. Hence $1/t=1+(1-u)z$. The conditional probability of $Y_v=1$ is $t(1-z)$, and the probability of $I_{b_i}=1$ is $t p_{x_i}$.

When the parent belongs to $U$, let $F,G$ lower bound the amounts subtracted at $v$ if free below or otherwise, respectively. In the first case the parent has $x=j+1$ and in the second $x=j$. The transfer table gives the following possibilities, with $m$ the number of the parent's children in $A$.

| case | maximum $u$ | $F$ | $G$ |
|---|---:|---:|---:|
| no active parent | 0 | 0 | 0 |
| $j=0$ | $1/2$ | 0.121 | 0 |
| $j=1,m=2$ | $1/3$ | 0 | 0.208 |
| $j=1,m=3$ | $1/3$ | 0.026 | 0.104 |
| $j=1,m\ge4$ | $1/3$ | 0.067 | 0 |
| $j=2$ | $1/5$ | 0.059 | −0.067 |
| $j\ge3$ | $1/9$ | 0 | 0 |

The two events with the parent present have conditional probabilities $tuz$ and $tu(1-z)$. Dividing the desired group bound by $t$ therefore reduces it to

$$
 \sum_i a_{x_i}+(1-c)(1-z)
 \le cK(1+(1-u)z)+u(Fz+G(1-z)). \tag{1}
$$

## Why the finite test suffices

By affinity in $u$ it suffices to check the displayed endpoints and zero. For fixed $\sum_i a_{x_i}$, the left minus right in (1) decreases with $K$ and with $z$, since $1-c+u(F-G)>0$. Every $x_i\ge4$ may thus be replaced by 3 in a worst-case test. The replacement reduces $K$ and $z$ and increases $a_{x_i}$.

Discarding the remaining nonpositive term proportional to $z$ bounds the difference by

$$
 1-c-uG-\sum_i(cx_i-a_{x_i}).
$$

The first part is less than one. Each subtracted quantity is nonnegative. A single zero among the $x_i$ costs one, so we need only $1,2,3$. Four ones, nine twos, or twenty-four threes already cost at least $1-c-uG$ in the respective cases. This leaves $4\cdot9\cdot24=864$ multisets at each of seven endpoints. [gate.py](gate.py) verifies (1) in all 6,048 cases by exact fractions, checks the cutoff inequalities, and rejects an altered transfer.

The resulting nonpositive expectations sum to the asserted bound because the transfers cancel on each outcome. Finally $\mu=|A|/2-E[M-2|U|]/2$, giving $943|A|/2000$.
