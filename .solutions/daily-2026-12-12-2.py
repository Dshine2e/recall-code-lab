import sys


def next_value(x, d):
    digits = []
    for _ in range(d):
        digits.append(x % 10)
        x //= 10
    digits.sort()
    small = 0
    for v in digits:
        small = small * 10 + v
    big = 0
    for v in reversed(digits):
        big = big * 10 + v
    return big - small


def main():
    data = sys.stdin.read().split()
    d = int(data[0])
    x = int(data[1])
    seq = [x]
    pos = {x: 0}
    while True:
        x = next_value(x, d)
        if x in pos:
            break
        pos[x] = len(seq)
        seq.append(x)
    k = len(seq)
    start = pos[x]
    print(k)
    print(k - start)
    print(" ".join(str(v).zfill(d) for v in seq[start:]))


main()
