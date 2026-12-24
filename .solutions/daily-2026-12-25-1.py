import sys


def main():
    data = sys.stdin.read().split()
    q = int(data[0])
    names = ["S", "M", "L", "XL"]
    fee = [3000, 4000, 6000, 9000]
    out = []
    total = 0
    rejected = 0
    pos = 1
    for _ in range(q):
        a, b, c, w, f = (int(x) for x in data[pos:pos + 5])
        pos += 5
        s = a + b + c
        if max(a, b, c) > 120 or s > 200 or w > 30:
            out.append("REJECT")
            rejected += 1
            continue
        if s <= 80:
            g1 = 0
        elif s <= 120:
            g1 = 1
        elif s <= 160:
            g1 = 2
        else:
            g1 = 3
        if w <= 2:
            g2 = 0
        elif w <= 5:
            g2 = 1
        elif w <= 15:
            g2 = 2
        else:
            g2 = 3
        g = max(g1, g2)
        if f == 1:
            g += 1
        if g > 3:
            out.append("REJECT")
            rejected += 1
            continue
        out.append(names[g])
        total += fee[g]
    out.append(f"{total} {rejected}")
    print("\n".join(out))


main()
