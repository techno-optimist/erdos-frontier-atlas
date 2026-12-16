# A two-state bound on the mean at high activity

Let $I$ be a weighted random independent set in a nonempty forest $T$, with probability proportional to $\lambda^{|I|}$. Use natural logarithms. Write $n=|V(T)|$, $a=\alpha(T)$, $\mu=E|I|$, and $L=\log\lambda$. Allow a degree cap $\Delta=d+1$ with integer $d\ge2$. Define
$$
 t_0=1,\qquad t_{i+1}=1+t_i^d,\qquad
 c=\lim_{j\to\infty}d^{-j}\log t_j,\qquad h=(d-1)c .
$$
These are the subtree growth constants of the [leading-order comparison](last_mean.md), with $h=\log\gamma_\Delta$. The convex potential below is the one from the [entropy proof](../edge/entropy.md).

**Theorem.** For $L\ge1000$,
$$
                 (L-c)(a-\mu)\le ha+n(L+2)e^{-L/400}.               \tag{1}
$$
This is uniform in $d$. For each **fixed finite** degree cap the [matching construction](stack.md) gives, for some $\kappa_d>0$,
$$
     \sup_T\left(1-\frac{\mu_\lambda(T)}{\alpha(T)}\right)
           =\frac{h}{L-c}+O_d(\lambda^{-\kappa_d}).
$$
The same holds in the large-order limit over connected trees. The unrestricted-degree [second term](hub.md) is different.

## 1. Potentials

Put $f(x)=\log(1+e^x)$ and $\sigma(x)=f'(x)$. On $x\ge0$ define
$$
         g(x)=f(dx),\qquad
         \Phi(x)=\lim_{j\to\infty}d^{-j}g^{\circ j}(x),\qquad
         \psi(x)=\Phi(x)-c.
$$
On all real $v$ put $F(v)=\psi(f(v))$. The successive increments of the approximants to $\Phi$ are between zero and $d^{-j-1}\log2$ at step $j+1$, so $\Phi$ is finite, increasing and convex. We have $\Phi(0)=c$ and $\Phi(g(x))=d\Phi(x)$. Summing the increments gives
$$
 x\le\Phi(x)\le x+\frac{e^{-dx}}{d-1},\qquad
 2/5<h\le\log2,\qquad 0<c\le\log2 .
$$
For the lower bound on $h$, use $t_2=5$ at $d=2$ and $t_1=2$ at $d\ge3$. In particular $F(0)=h$. For any list of at most $d$ nonnegative $y_i$, padding by zeros and applying Jensen gives
$$
                    h+\sum_i\psi(y_i)\ \ge\ F\left(\sum_i y_i\right).       \tag{2}
$$
The derivative $\Phi'(x)$ is the product of $\sigma(d g^{\circ j}(x))$ for $j\ge0$. Indeed the finite products are the derivatives of the approximants and converge uniformly since the omitted deficits from one are summably small even at $x=0$. All factors increase with $d$, so the product is least for $d=2$.

In that binary case put $w=e^x$ and $w'=1+w^2$. The product is at least $1-1/w^2$. For finite products this follows by induction from
$$
      \frac{w^2}{w'}\left(1-\frac1{(w')^2}\right)\ge1-\frac1{w^2}.
$$
In particular keeping the first factor exact bounds the product below by $(w^2/w')(1-1/(w')^2)\ge3/8$ for $w\ge1$. Thus
$$
       \tfrac38 y\le\psi(y)\le y,\qquad F(v)\ge v-c,\qquad
       F(v)\le v-c+2e^{-v}\quad(v\ge0).                              \tag{3}
$$

## 2. A scalar comparison

For $l\ge v$ we have
$$
          (1+e^v)(F(l)-F(v))-e^v(l-v)\ \ge\ -1/10 .                \tag{4}
$$
Indeed put $p=\sigma(v)$, $q=\sigma(l)$ and $w=q-p$. The bound $\Phi'(x)\ge1-e^{-2x}$ gives
$$
  F(l)-F(v)\ge f(l)-f(v)-\tfrac12\big((1-p)^2-(1-q)^2\big).
$$
Now $f(l)-f(v)-p(l-v)$ equals the relative entropy
$$
         p\log(p/q)+(1-p)\log((1-p)/(1-q))\ge 2w^2.
$$
This last inequality follows by differentiating in $q$ and integrating $(q-p)/(q(1-q))\ge4(q-p)$ from $p$ to $q$. Thus the left side of (4) is at least
$$
                \frac{(5/2)w^2}{1-p}-w\ge-\frac{1-p}{10}.
$$

## 3. Two budgets at each root

Root each tree at a leaf, or at its only vertex. Every vertex has at most $d$ children. In a descendant tree let $a$ denote the maximum size, $a^0$ the maximum with root vacant, and $\delta=a-a^0$. Write $\mu^0,\mu^1$ for the two conditional means and $\mu$ for the ordinary mean. Call a vertex required if $\delta=1$, and optional otherwise. If $k$ is the number of required children then
$$
      a=\delta+\sum_i a_i,\qquad \delta=\mathbf1_{\{k=0\}}.
$$
Indeed leaving the root vacant allows all child maxima, and occupying it changes the best size by $1-k$. With root odds $R$ we have
$$
             R=\lambda\prod_i(1+R_i)^{-1},\qquad p=R/(1+R).
$$

Set $M=L-c$ and introduce
$$
 U=ha-M(a-\mu),\qquad V=ha-M(a^0-\mu^0),\qquad
 W=ha-M(a-\mu^1).
$$
The root recursions give
$$
 \begin{split}
 V&=h\delta+\sum_i U_i,\\
 W&=h\delta+\sum_i V_i-(k+\delta-1)M,\\
 U&=(1-p)(V-M\delta)+pW .
 \end{split}                                                       \tag{5}
$$
The vacant budget $V$ uses the attainable size $a^0$ in its difference, which accounts for the $M\delta$ correction in the last line.

Write $\varepsilon=1/100$. We prove the following lower bounds, each up to an additive error of at most $E=(L+2)e^{-L/400}$ times the number of vertices in the descendant tree.

* At an optional vertex put $v=\log R$ and $y=f(v)=\log(1+R)$. Then
$$
       U\ge\psi(y),\qquad V\ge\min(\psi(y),\varepsilon(L-y)_+).
                                                                    \tag{6}
$$
* At a required vertex all children are optional. Put $s=\sum_i y_i$, $t=L-s$, $z=f(t)=\log(1+R)$ and $l=\max(0,L-z)$. Then
$$
    V\ge F(s),\qquad
    U\ge\max\{1/10,\ \min(F(l),\varepsilon z)\}.                     \tag{7}
$$

In the induction below we suppress inherited errors. Equivalently add $E$ times each child's order to both of its budgets before evaluating (5). This increases each of $V,W,U$ by exactly the sum of those corrections, leaving $E$ for the present step.

## 4. Required vertices

Here $k=0$. Equation (2) gives $V=h+\sum_i U_i\ge F(s)$. In particular $V-M\ge s-L=-t$. We have $W\ge h$ and $p=\sigma(t)=1-e^{-z}$. Thus $U\ge ph-(1-p)t$. For $t\le0$ this is at least $h/2$, by $p\ge 1/2+t/4$ and $1-p\ge1/2$. This exceeds both $1/10$ and $\varepsilon z$.

Suppose $t\ge0$. Here the lower bound $1/10$ needs a little of the surplus in the child budgets. Pad the list of children to length $d$ with $y_i=0$, taking zero for both budgets of such a child. Then
$$
    V-M\ge -t+\sum_i(\Phi(y_i)-y_i),\qquad
    W\ge h+\sum_i\min(\psi(y_i),\varepsilon(L-y_i)).
$$
The first inequality uses $h+c=dc$ and $s=L-t$. All but at most one $y_i$ are at most $L/2$. For each such child the combined contribution beyond the baseline $ph-(1-p)t$ is at least
$$
  (1-p)\max(0,c-5y_i/8) + p\min(3y_i/8,\varepsilon L/2)
        \ \ge\ c\min(1-p,3p/5).
$$
Use (3) for the first estimate. For the second the linear interval $[0,8c/5]$ has its minimum at an endpoint and the second term alone suffices thereafter. Consequently
$$
              U\ge ph-(1-p)t+h\min(1-p,3p/5).
$$
If $p\ge5/8$, the bound is $h-t/(1+e^t)>1/10$. Indeed $t/(1+e^t)<3/10$ for $t\ge0$ by minimizing $3(1+e^t)-10t$ at $t=\log(10/3)<13/10$. If $1/2\le p\le5/8$, then $t\le\log(5/3)<8/15$ so $t/(1+e^t)\le t/(2+t)<4/19$. In this case $U\ge(8/5)ph-4/19\ge(4/5)h-4/19>1/10$.

Let $t>0$. When $W\ge h+\varepsilon t$,
$$
     U-\varepsilon z
       \ge ph-(1+\varepsilon)(1-p)t-\varepsilon\log(1+e^{-t})>0.
$$
Indeed division by $p$ gives a lower bound $h-(1+\varepsilon)/e-2\varepsilon\log2>0$.

Otherwise every child has the first entry of the minimum in (6) available. If a child used the second entry it would contribute at least $\varepsilon(L-y_i)\ge\varepsilon t$ to $W-h$. Thus $W\ge F(s)$ by (2), which forces $s<L/2$ since $F(s)\ge s-c$. Now
$$
              U\ge F(s)-(1-p)M\ge F(l)-L e^{-L/2}.
$$
Here $l\le s$ and $t>L/2$. This proves (7), also for a leaf.

## 5. Optional vertices

There are $k\ge1$ required children. Sum their $z_i$ from (7) and let $r$ be the sum of $y_i$ at the remaining children. Then
$$
                       v=L-\sum_{i\ {\rm required}}z_i-r .
$$
In particular $v\le l_i$ at each required child.

First suppose the first entry $F(l_i)$ of the minimum in (7) is available at some required child $i$. Then $V\ge F(l_i)\ge F(v)=\psi(y)$. If $k=1$, also $W\ge F(s_i)\ge F(l_i)$, proving (6). For $k\ge2$ choose another required child $j$. We have
$$
 V\ge F(l_i)+1/10,\qquad
 W\ge F(l_i)-\sum_{b\ne i,\ {\rm required}}z_b
      \ge F(l_i)-(l_i-v).
$$
Indeed $V_b-M\ge s_b-L\ge-z_b$ for the other required children. The comparison (4) says exactly that $U=(V+e^v W)/(1+e^v)\ge F(v)$.

In the remaining case each required child contributes at least $\varepsilon z_i$ to $V$. Other children contribute at least $\varepsilon y_i$ by (3). Consequently
$$
      V\ge\varepsilon(L-v)\ge\varepsilon(L-y)_+,\qquad
      W\ge\sum_{i\ {\rm required}}(L-z_i-c)-(k-1)M\ge v-c .
$$
For $v\le L/400$ we have
$$
        F(v)+e^v\big(F(v)-v+c\big)
               \le L/400+\log2+2\le\varepsilon(L-v) .
$$
Use (3) when $v\ge0$ and $F(v)\le\log2$, $-v e^v\le1/e$ otherwise. The displayed bound implies $U\ge F(v)$. For $v>L/400$, dropping the nonnegative term from $V$ gives
$$
                 U\ge p(v-c)\ge F(v)-(L+2)e^{-L/400}
$$
by (3). This finishes (6).

The lower bounds for $U$ are nonnegative except for the accumulated errors. Sum over the top roots to obtain (1).
