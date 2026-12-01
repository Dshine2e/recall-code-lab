import sys, heapq

def main():
    data = sys.stdin.buffer.read().split()
    n, L, p = int(data[0]), int(data[1]), int(data[2])
    st = sorted((int(data[3 + 2 * i]), int(data[4 + 2 * i])) for i in range(n))
    st.append((L, 0))
    heap = []
    reach = p
    stops = 0
    for d, c in st:
        while reach < d:
            if not heap:
                print(-1)
                return
            reach += -heapq.heappop(heap)
            stops += 1
        heapq.heappush(heap, -c)
    print(stops)

main()
