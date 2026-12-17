import sys, heapq
def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    h = [-int(x) for x in data[2:2 + n]]
    heapq.heapify(h)
    for _ in range(k):
        x = -h[0]
        heapq.heapreplace(h, -(x - x // 2))
    print(-sum(h))
    print(-h[0])
main()
