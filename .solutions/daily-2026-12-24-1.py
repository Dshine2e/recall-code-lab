import sys
def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    total = 0
    transfers = 0
    chain = 0
    prev = None
    best = -1
    best_idx = 0
    for i in range(n):
        t = int(data[1 + 2 * i])
        d = int(data[2 + 2 * i])
        extra = 0
        if d > 10:
            extra = (d - 10 + 4) // 5 * 100
        if prev is not None and t - prev <= 30 and chain < 3:
            fare = extra
            chain += 1
            transfers += 1
        else:
            fare = 1200 + extra
            chain = 0
        total += fare
        if fare > best:
            best = fare
            best_idx = i + 1
        prev = t
    print(total)
    print(transfers)
    print(best, best_idx)
main()
