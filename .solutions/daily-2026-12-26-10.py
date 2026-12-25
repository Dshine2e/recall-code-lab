import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, cap = int(data[0]), int(data[1])
    items = [(int(data[2 + 2 * i]), int(data[3 + 2 * i])) for i in range(n)]
    total = sum(v for _, v in items)
    INF = float('inf')
    best = [INF] * (total + 1)  # best[s] = 가치 합이 정확히 s 일 때 가장 가벼운 무게
    best[0] = 0
    top = 0
    for w, v in items:
        top += v
        for s in range(top, v - 1, -1):
            c = best[s - v] + w
            if c < best[s]:
                best[s] = c
    for s in range(total, -1, -1):
        if best[s] <= cap:
            print(s, best[s])
            return

main()
