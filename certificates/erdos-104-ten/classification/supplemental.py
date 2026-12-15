"""Optional checks separate from classify.py, using the upper proof's review directory."""
import pathlib as _pathlib
from pathlib import Path
from tempfile import TemporaryDirectory
import sys,json,subprocess
here = _pathlib.Path(__file__).resolve().parent
ten = here.parent
sys.path[:0] = [str(here),str(ten/'review')]
import classify as cf
import audit as alt
from exact import branches, impose, safe_rows

def prefix(binary,frame,start):
    x,w,d = frame
    r = safe_rows(w,d)
    assert all(alt.zero(w,q) for q in r)
    data = f'{len(w)} {len(r)} {start}\n'+''.join(' '.join(map(str,t))+'\n' for t in r)
    result = subprocess.check_output([binary],input=data.encode()).decode().splitlines()
    summary = result.pop()
    if summary=='repeat':
        assert any(len(set(t)) <= 4 and any(t.count(i)>2 for i in t) for t in r)
        assert not result
    else:
        assert summary==f'total {len(result)}'
    return [tuple(map(int,t.split()[1:])) for t in result]

def check(tmp):
    cases = {int(k):v for k,v in json.loads((here/'cases.json').read_text()).items()}
    word = alt.compile_source(ten/'review'/'words.cpp',tmp)
    major = alt.compile_source(ten/'order.cpp',tmp)
    frame, = branches(cases[cf.OTHER])
    orders = cf.sweep(major,frame,True)
    assert sorted(prefix(word,frame,orders[0][0]))==sorted(orders)
    _,w,d = frame
    rows,blocked = cf.block_pairs(w,d)
    strict = {(a,-b) for a,b in blocked}
    seen = set()
    for line in (here/'proof387843.txt').read_text().splitlines():
        k,*weights = map(int,line.split())
        assert len(weights)==180
        # review/audit.py expects space for 51 sextuples and two midpoint
        # identities. There are only 36 sextuples here, so pad with zeros.
        coeff = alt.build(rows,weights+[0]*(257-len(weights)))
        alt.arc(coeff,orders[k],strict,1,True)
        for f in cf.MAPS:
            labels = tuple(f[i-1] if i>0 else -f[-i-1] for i in orders[k])
            labels += alt.neg(labels)
            idx = labels.index(orders[0][0])
            # Read both directions starting at the distinguished label.
            seen.add((labels+labels)[idx:idx+19])
            seen.add((labels+labels)[idx+38:idx+19:-1])
    assert seen==set(orders) and len(seen)==1548
    print('Matched independent prefixes, arc sums and orbit coverage on 1548 orders')
    source, = branches(cases[cf.LAST])
    _,w,d = source
    _,blocked = cf.block_pairs(w,d)
    count=0
    for k,f in cf.TRANSFERS.items():
        T=cases[k]
        (x,v,d), = branches(T)
        assert alt.rank([a+alt.signed(v,b) for a,b in zip(w,f)])==alt.rank(w)
        images = {i:f[i-1] if i>0 else -f[-i-1] for i in range(-20,21) if i}
        target = {(images[a],images[b]) for a,b in blocked}
        _,known = cf.block_pairs(v,d)
        for a,b in sorted(target-known):
            if (a,b) in known:
                continue
            for frame in branches(T,impose(x,v,[(a,b)])):
                assert not prefix(word,frame,1)
            known.update([(a,b),(b,a),(-a,-b),(-b,-a)])
            count+=1
    assert count==4
    print('All nine signed maps pass rational rank tests, all four extra collision assumptions fail')
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    with TemporaryDirectory() as tmp:
        check(tmp)
