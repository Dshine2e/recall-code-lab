import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, cap = int(data[0]), int(data[1])
    size = [0] * n
    left = [0] * n
    for i in range(n):
        size[i] = int(data[2 + 2 * i])
        left[i] = int(data[3 + 2 * i])
    q = deque(range(n))
    last = [0] * n
    runs = 0
    while q:
        runs += 1
        total = 0
        boarded = []
        while q and total + size[q[0]] <= cap:
            g = q.popleft()
            total += size[g]
            boarded.append(g)
        for g in boarded:
            left[g] -= 1
            if left[g] > 0:
                q.append(g)
            else:
                last[g] = runs
    sys.stdout.write(str(runs) + "\n" + " ".join(map(str, last)) + "\n")


main()
