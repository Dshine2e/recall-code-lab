import sys
from functools import cmp_to_key


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    t = [int(x) for x in data[1:1 + 2 * n:2]]
    w = [int(x) for x in data[2:2 + 2 * n:2]]

    def cmp(i, j):
        a, b = t[i] * w[j], t[j] * w[i]
        if a != b:
            return -1 if a < b else 1
        return -1 if i < j else (1 if i > j else 0)

    order = sorted(range(n), key=cmp_to_key(cmp))
    now = 0
    total = 0
    for i in order:
        now += t[i]
        total += w[i] * now
    sys.stdout.write(f"{total}\n{' '.join(str(i + 1) for i in order)}\n")


main()
