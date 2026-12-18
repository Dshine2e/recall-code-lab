import sys


def can_move(piece, a, b):
    c1, r1 = ord(a[0]) - ord('a'), int(a[1])
    c2, r2 = ord(b[0]) - ord('a'), int(b[1])
    dc, dr = c2 - c1, r2 - r1
    x, y = abs(dc), abs(dr)
    if x == 0 and y == 0:
        return False
    if piece == 'K':
        return x <= 1 and y <= 1
    if piece == 'Q':
        return x == 0 or y == 0 or x == y
    if piece == 'R':
        return x == 0 or y == 0
    if piece == 'B':
        return x == y
    if piece == 'N':
        return (x == 1 and y == 2) or (x == 2 and y == 1)
    # P
    if dc != 0:
        return False
    if dr == 1:
        return True
    return dr == 2 and r1 == 2


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    out = []
    yes = 0
    for i in range(n):
        p, a, b = data[1 + 3 * i], data[2 + 3 * i], data[3 + 3 * i]
        ok = can_move(p, a, b)
        yes += ok
        out.append("YES" if ok else "NO")
    out.append(str(yes))
    print("\n".join(out))


main()
