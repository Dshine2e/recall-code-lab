import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    h = list(map(int, data[1:1 + n]))
    hi, lo = max(h), min(h)
    his = [i for i in range(n) if h[i] == hi]
    los = [i for i in range(n) if h[i] == lo]
    best = None
    for i in his:
        for j in los:
            d = abs(i - j)
            if best is None or d < best:
                best = d
    print(hi, lo)
    print(best)

main()
