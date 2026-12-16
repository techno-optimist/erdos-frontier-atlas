"""Mean and variance comparisons for the fixed-rank threshold. Python 3.9+."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
import json

HERE=Path(__file__).resolve().parent
L=F(113,2)
GOAL=F(882760,10**6)
TABLE=(
    (
        1418648, 1530546, 1575763, 1571940, 1568067, 1546607, 1521027,
        1495396, 1469716, 1443985, 1418205, 1392374, 1366494, 1340564,
        1314583, 1288553, 1233638, 1151193, 1059500, 967758, 875965,
        784122, 692229, 600287, 508294, 416251, 324158, 221731,
        103006, -28888, -267274, -505710, -2042614,
    ),
    (
        1418648, 1530546, 1642394, 1647154, 1617545, 1587887, 1558178,
        1528420, 1498611, 1468753, 1438845, 1408886, 1378878, 1348819,
        1318711, 1288553, 1233638, 1151193, 1059500, 967758, 875965,
        784122, 692229, 600287, 508294, 416251, 324158, 232016,
        126477, 20888, -84750, -190439, -296178,
    ),
    (
        20, -22220, -74335, -126500, -178715, -230980, -284931,
        -340766, -396651, -458709, -521912, -588253, -655468, -722732,
        -796315, -870782, -945299, -1021040, -1096831, -1172672, -1294698,
        -1416774, -1538901, -1661077, -1797828, -1959106, -2135017, -2348479,
        -2721181, -3503046, -5668648, -7834299, -10000000,
    ),
    (
        87, -22220, -57915, -96748, -140578, -184458, -231296,
        -280020, -331542, -383114, -434736, -486408, -538130, -589902,
        -641724, -693596, -793421, -900879, -1008386, -1118657, -1253810,
        -1389013, -1524997, -1661077, -1797828, -1939964, -2135017, -2348479,
        -2561992, -2950722, -3494188, -4227501, -4960865,
    ),
)


def need(ok,why):
    if not ok:
        raise ArithmeticError(why)


def mean():
    # Load an isolated copy of the exact chord checker with the new activity.
    module=run_path(str(HERE/"annuli.py"))
    partition=module["partition"]
    q=L/(1+L)
    partition.__globals__.update(LAM=L,Q=q,GOAL=GOAL)
    log=module["log_bounds"]
    need(33*3**33>module["SCALE"],"log tail")
    periods=log(1+q),log(1+L)
    need(len(TABLE)==4,"rows")
    rows=[[F(y,10**7) for y in row] for row in TABLE]
    for row in rows:
        need(len(row)==33 and row[0]>=0,"knots")
        need(all(2*b>=a+c for a,b,c in zip(row,row[1:],row[2:])),"concavity")
    need(all(g>=f>=G>=F1 for f,g,F1,G in zip(*rows)),"order")
    tests=[partition(rows,periods,b,j) for b in (0,1) for j in range(33)]
    return sum(n for n,_ in tests),max(m for _,m in tests)


def powers():
    module=run_path(str(HERE/"powers.py"))
    I=module["I"]
    ln=module["ln"]
    low,high=66869,67001
    p=I(F(low,100000),F(high,100000))
    need(p.lo/(1-p.lo)**4<F(55501,1000),"lower activity")
    need(p.hi/(1-p.hi)**4>L,"upper activity")
    beta=1-ln(1/p)/ln(I(3))
    need(F(63368,10**5)<beta.lo<=beta.hi<F(63549,10**5),"exponent")
    counts=[module["prove"](I(F(j,100000),F(min(j+10,high),100000)))
            for j in range(low,high,10)]
    return len(counts),[sum(x) for x in zip(*counts)]


if __name__=="__main__":
    print(json.dumps({"mean":[str(GOAL),*mean()],"powers":powers()}))
