"""Finite arithmetic for P243. No claim about the unrestricted problem."""
import json
import pathlib as _pathlib
import subprocess
import sys

HERE = _pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import check_rates
import quadratic
import replay


def need(test, message):
    if not test:
        raise ValueError(message)


def forward(A,b,p,t,depth):
    # Independently propagate the two original recurrence updates.
    # Use all residues for the entering denominator, even imprimitive ones.
    possible = set(range(p))
    for i in range(t-depth,t+1):
        x,y = [A*j*(j+1)+b for j in (i,i+1)]
        possible = {a*v%p for v in possible for a in range(p) if (a*x-v-y)%p==0}
    return possible


def main():
    check_rates.main()
    replay.replay()
    count = 0
    for k in range(3,49):
        for p in replay.primes(101):
            one = check_rates.forbidden(k,p)
            _,two = replay.tests(k,p)
            need(one==two,'inconsistent local tests')
            count += 1
    need(count==1196,'missing local tests')
    quadratic.main()
    subprocess.run([sys.executable,'-IB',str(HERE/'quadratic_replay.py')],check=True)
    for (A,b),trial in quadratic.TESTS.items():
        need(not forward(A,b,*trial),'surviving forward state')
    need(forward(16,-1,11,4,4),'damaged forward control passed')
    print(json.dumps(dict(problem=243,surface='S:gap:243:cc14334a',
                          higher_residue_agreements=count,
                          quadratic_forward_exclusions=6,
                          finite_survivors=0,formal_verification=False,
                          erdos243_solved=False),separators=(',',':')))


if __name__=='__main__':
    main()
