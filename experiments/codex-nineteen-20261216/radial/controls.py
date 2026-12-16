"""Break the direct and switch inputs in predictable ways."""
import check


def reject(function, rows, reason):
    try:
        function(rows, keys)
    except ValueError as error:
        if reason in str(error):
            return
        raise
    raise AssertionError(f'accepted damaged input ({reason})')


if __name__ == '__main__':
    keys = check.destinations()
    lines = (check.HERE / 'moves.txt').read_text().splitlines()
    check.switches(lines, keys)
    reject(check.switches, lines[:-1], 'missing split')
    reject(check.switches, lines+[lines[0]], 'duplicate')
    r, b, y, m, first, second = lines[0].split()
    reverse = ' '.join((r, b, y, str((1 << int(y))-1-int(m)), first, second))
    reject(check.switches, lines+[reverse], 'duplicate')
    reject(check.switches, [reverse]+lines[1:], 'absent parent or edge')
    reject(check.switches, [' '.join((r, b, y, '0', first, second))], 'nontrivial')
    words = (check.HERE / 'direct.txt').read_text().splitlines()
    reject(check.direct, [words[0], words[0]], 'duplicate')
    r, b, first, second = words[0].split()
    reject(check.direct, [' '.join((r, b, first, first))], 'wrong tree size')
    reject(check.direct, [' '.join(('A32', b, first, second))], 'wrong shape')
    keys.clear()
    reject(check.direct, words[:1], 'wrong remainder')
    print('PASS all 48 switches and nine damaged inputs')
