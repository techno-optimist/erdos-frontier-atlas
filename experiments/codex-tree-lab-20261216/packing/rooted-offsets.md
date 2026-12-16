# Selecting cycle offsets in quadratic time

The [distance theorem](path-offsets.md) requires an offset schedule.
Given $m$ distances between 1 and $m$, [rooted_offsets.py](rooted_offsets.py)
chooses a common step $0\le k<m/2$, an offset $x_i$ and two positions
for each request in $O(m^2)$ operations and $O(m)$ working words.
We count operations on integers of $O(\log(m+1))$ bits.
Assigning cycles by Hall's theorem and lifting signs are separate steps.

For $n=2m+1$ write $J_i$ for the index of the distance $d_i$ as in
[§3](path-offsets.md), so $\|2J_i\|=d_i$. Extend the notation
$t_i=m-J_i$ to **all** requests. Then $\|2t_i+1\|=d_i$, so a special
request $e$ can use either $t_e$ or $t_e+k$ as offset. Also
$c_i=b_{J_i}$ from (2) is still the offset for using both copies of
a single class at $k=0$. When $J_i>k$, formula (3) for the high offset
continues to hold by (1). If $\sum c_i=0$ modulo $m$ we are already done.
This handles every constant list, including $m=1$.

## Two procedures

**One adjustable interval.** Choose a special request $e$ and an
adjustable regular request $p$. Permit a whole interval of offsets
for $p$, and one or two options for each other request. Begin with
all residues in that interval. Use the first option elsewhere as the
baseline. Each second option gives a change $\delta$ that can be added
or skipped. The target is the negative of the sum of the baseline
offsets outside $p$.

Keep the reached residues in a list. To process a change $\delta$,
visit each residue $v$ present at the start of the step and append
$v+\delta$ if new, recording its predecessor $v$ and the request index.
Every predecessor link goes back to an earlier step. Following links
from the target to the initial interval specifies the changes to use
and the offset for $p$. Each of $O(m)$ steps costs $O(m)$ operations.
Only the first witness for each residue is stored. Processing order is
immaterial since the final set is the sum of the indicated option sets.

**Scanning the special request and step.** For even $m$ in §§5–6 reserve
a particular minimum $t_p=a$ as a regular request. Test the allowed
special indices $e$ and steps $k$. Every regular offset except possibly
that of $p$ is taken high. Their sum, excluding $p$, is
$$
     (-1)^k\left(\sum_i c_i-c_e-c_p\right)
               +(m-2)\lfloor k/2\rfloor\pmod m .
$$
For each endpoint choice of the special request this determines the
only possible offset at $p$. Test its eligibility directly. After one
initial sum this costs a bounded number of operations per $(e,k)$,
so all trials together take $O(m^2)$. Materialize all offsets only
when a trial succeeds.

## Dispatch

Use the proof of the distance theorem with the following choices.

* In §3 take the interval $[k,m-1]$ at a minimum $J_i=k<m/2$.
  Take $x=k$ for other requests with that same index. For larger
  indices either high or valid low offsets can be used. The special request has both endpoint choices.
* In §5 for odd $m$ take $k=\max t_i$ and the interval $[0,k-1]$
  at a maximum. For another maximum keep low options 0 and 1 if $k>1$,
  or 0 and the high option if $k=1$. A smaller regular index $t_i$
  gets its high and low offsets from (3) and (4). The interval-growth
  argument proves reachability.
* For even $m$ with distance $m$, scan with this request special.
  Test the high offset at $p$, the low one from (4) when $a<k$,
  and the whole low interval when $0<a=k$.
* For §6 with $2\max t_i\ge m/2$ use the same interval procedure
  as in the odd case. Preserve both a maximum and a minimum as
  regular requests. The minimum's change of $m/2$ suffices.
* Otherwise scan all possible $e\ne p$ and take the high offset at
  $p$ or the low one only if $a<k$. Failure leaves just one value
  $b$ outside the reserved minimum by §6. Make that minimum special,
  and use the interval procedure at $k=b$.

The output for each request is its offset and two actual circular
positions. The verification reads each position through the projected
path and checks the requested distance, the class pair or spoke,
the number of special requests, and the total offset modulo $m$.

## Replay

Run `python3 -IB rooted_offsets.py`. The program checks all $125,476$
distance multisets with $1\le m\le10$ ($n\le21$), followed by $672$
fixed-seed and structured examples through $m=512$.

A further 20 cases force the last fallback, including $m=1016$.
For an even parameter $b\ge2$ use $m=8b+2$ and a single $t=0$ among
$m-1$ copies of $t=b$. For odd $b\ge3$ use $m=8b$ and one $t=1$
instead. These tests check that a failed scan is handled constructively.
The scan alone is insufficient. For example, take $m=18$ with one
distance 1 and seventeen copies of distance 5. Reserving the minimum
and choosing any other request as special gives $z=9$ and $w=5$
modulo 18, both missed by the scan in §6. Reversing the roles and
choosing $k=2$ allows the repeated requests to adjust the sum freely.
