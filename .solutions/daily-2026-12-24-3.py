import sys
DIG = "0123456789ABCDEF"
def hexval(c):
    return DIG.index(c.upper())
def main():
    lines = sys.stdin.read().split('\n')
    n = int(lines[0])
    out = []
    for line in lines[1:1 + n]:
        line = line.strip()
        if line.startswith('#'):
            h = line[1:]
            if len(h) == 3:
                h = h[0] * 2 + h[1] * 2 + h[2] * 2
            vals = []
            for k in range(3):
                vals.append(hexval(h[2 * k]) * 16 + hexval(h[2 * k + 1]))
            out.append(' '.join(map(str, vals)))
        else:
            vals = list(map(int, line.split()))
            pairs = [(v // 16, v % 16) for v in vals]
            if all(a == b for a, b in pairs):
                out.append('#' + ''.join(DIG[a] for a, b in pairs))
            else:
                out.append('#' + ''.join(DIG[a] + DIG[b] for a, b in pairs))
    print('\n'.join(out))
main()
