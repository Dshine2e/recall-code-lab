import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    c = [0] * (n + 1)
    s = [0] * (n + 1)
    for i in range(1, n + 1):
        c[i] = int(data[2 * i - 1])
        s[i] = int(data[2 * i])
    # 반 → 점수 내림차순 → 번호 오름차순
    order = sorted(range(1, n + 1), key=lambda i: (c[i], -s[i], i))
    rank = [0] * (n + 1)
    prev_class = None
    r = 0
    for i in order:
        if c[i] != prev_class:
            prev_class = c[i]
            r = 0
        r += 1
        rank[i] = r
    final = sorted(range(1, n + 1), key=lambda i: (rank[i], -s[i], i))
    sys.stdout.write(" ".join(map(str, final)) + "\n")


main()
