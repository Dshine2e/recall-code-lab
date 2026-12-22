import sys


def fmt(t):
    day, rest = divmod(t, 1440)
    s = f"{rest // 60:02d}:{rest % 60:02d}"
    if day > 0:
        s += f"+{day}"
    return s


def main():
    data = sys.stdin.read().split()
    hh, mm = data[0].split(":")
    n, b = int(data[1]), int(data[2])
    k, g = int(data[3]), int(data[4])
    lens = list(map(int, data[5:5 + n]))
    start = int(hh) * 60 + int(mm)
    t = start
    out = []
    for i in range(1, n + 1):
        end = t + lens[i - 1]
        out.append(f"{i} {fmt(t)}-{fmt(end)}")
        t = end
        if i < n:
            t += g if i == k else b
    total = t - start
    out.append(f"TOTAL {total // 60} {total % 60}")
    print("\n".join(out))


main()
