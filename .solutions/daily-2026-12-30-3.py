import sys


def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for s in data[1:1 + t]:
        rest = 0
        # 오른쪽에서 두 번째 자리부터: 두 배, 그대로, 두 배, ...
        double = True
        for ch in reversed(s[:-1]):
            d = int(ch)
            if double:
                d *= 2
                if d > 9:
                    d -= 9
            rest += d
            double = not double
        last = int(s[-1])
        if (rest + last) % 10 == 0:
            out.append("OK")
        else:
            out.append("FIX " + str((10 - rest % 10) % 10))
    print("\n".join(out))


main()
