import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, m, cap = int(data[0]), int(data[1]), int(data[2])
    diff = [0] * (n + 2)
    idx = 3
    for _ in range(m):
        a, b, c = int(data[idx]), int(data[idx + 1]), int(data[idx + 2])
        idx += 3
        diff[a] += c
        diff[b] -= c
    load = 0
    best = 0
    over = 0
    first = -1
    for i in range(1, n):
        load += diff[i]
        if load > best:
            best = load
        if load > cap:
            over += 1
            if first == -1:
                first = i
    print(best)
    print(over)
    print(first)

main()
