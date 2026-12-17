"""Check a changed H17 on specified rows, from graphs and edge differences."""
from pathlib import Path
import runpy
import sys
from hashlib import sha256

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2] / 'certificates' / 'erdos-743-parity'
helpers = runpy.run_path(str(ROOT / 'odd.py'))
base, Host = helpers['base'], helpers['Host']
require = helpers['require']


def changed():
    adj = list(base.half(17)) + [0]
    adj[0] ^= (1 << 14) | (1 << 17)
    adj[14] ^= 1
    adj[17] ^= 1
    return Host(18, list(map(str, adj)), 72)


def verify(source):
    source = iter(source)
    rooted, shapes = base.catalogue(17)
    blocks, arcs, language = base.parse(helpers['prefix'](source), 15, rooted, shapes)
    print('Lower blocks', len(blocks), 'injections', arcs, flush=True)
    root = changed()
    active = {}
    forward = {}
    current = None
    products = outer = inner = direct = 0

    def tree(adj, k):
        return base.tree_shape(adj, k, rooted, shapes)

    def terminal(token):
        h = base.number(token)
        require(h < len(blocks) and blocks[h].k == 13 and language.accepts(13, (h,)),
                'invalid destination')
        return blocks[h]

    def close():
        if current is None:
            return
        require(left and right, 'empty product')
        if first == 17:
            for i in left:
                require(i in forward, 'unexpected row')
                forward[i] |= right
        else:
            cols = sum(1 << i for i in left)
            for i in forward:
                if (right >> i) & 1:
                    forward[i] |= cols

    for raw in source:
        f = raw.split()
        if len(f) == 19 and f[0] == b'T' and not (products or direct):
            key = base.number(f[1])
            adj, _ = base.graph(17, f[2:], 16)
            i = tree(adj, 17)
            require(key not in active and i not in forward, 'repeated target')
            active[key] = i
            forward[i] = 0
        elif len(f) > 2 and f[0] in (b'H', b'M') and not direct:
            close()
            first = base.number(f[1])
            require(first in (15, 17), 'wrong first order')
            second = 32 - first
            current = Host(second, f[2:], 73-first)
            shortcut = f[0] == b'H'
            if shortcut:
                require(first == 17 and current.adj == base.half(15), 'bad shortcut')
            left = set()
            right = language.all[15] if shortcut else 0
            products += 1
        elif len(f) == 2 and f[0] == b'A' and current is not None:
            left.add(tree(base.difference(root, current, f[1]), first))
            outer += 1
        elif len(f) == 3 and f[0] == b'B' and current is not None and not shortcut:
            right |= 1 << tree(base.difference(current, terminal(f[1]), f[2]), second)
            inner += 1
        elif len(f) == 21 and f[0] == b'D':
            close()
            current = None
            rem = list(base.difference(root, terminal(f[1]), f[2]))
            red = tuple(map(base.number, f[3:]))
            # One of the 18 labels may be isolated in this 17-tree.
            require(sum(bin(v).count('1') for v in red) == 32, 'wrong size')
            for v, mask in enumerate(red):
                require(not mask & ~rem[v], 'absent edge')
                for w in range(v):
                    require((mask >> w) & 1 == (red[w] >> v) & 1, 'asymmetric tree')
                rem[v] ^= mask
            a = tree(red, 17)
            b = tree(rem, 15)
            require(a in forward and not ((forward[a] >> b) & 1), 'unexpected direct pair')
            forward[a] |= 1 << b
            direct += 1
        else:
            raise ValueError('invalid record')
    close()
    require(len(forward) == 134 and len(shapes[15]) == 7741, 'wrong dimensions')
    require(all(mask == language.all[15] for mask in forward.values()), 'uncovered pair')
    print('Products', products, 'outer', outer, 'inner', inner, 'direct', direct)
    table = ''.join(f'{k} {v}\n' for k, v in sorted(active.items())).encode('ascii')
    digest = sha256(table).hexdigest()
    require(digest == '7bf7e162623acc875576e2b96192278780d77a060bdeaf66bb9e0bb8de2a8910',
            'unexpected correspondence between targets and centroid ranks')
    print('Row correspondence', digest)
    print('PASS', len(forward), 'rows,', len(forward) * len(shapes[15]), 'pairs')
    return table


if __name__ == '__main__':
    verify(sys.stdin.buffer)
