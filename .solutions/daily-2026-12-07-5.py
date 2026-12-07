import sys
import heapq


def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    idx = 1
    heap = []
    price = {}
    out = []
    for _ in range(q):
        t = data[idx]
        idx += 1
        if t == b"1":
            x, p = int(data[idx]), int(data[idx + 1])
            idx += 2
            price[x] = p
            heapq.heappush(heap, (p, x))
        elif t == b"2":
            x = int(data[idx])
            idx += 1
            price.pop(x, None)
        else:
            while heap and price.get(heap[0][1]) != heap[0][0]:
                heapq.heappop(heap)
            if not heap:
                out.append("EMPTY")
                continue
            p, x = heap[0]
            out.append(f"{x} {p}")
            if t == b"4":
                heapq.heappop(heap)
                del price[x]
    sys.stdout.write("\n".join(out) + "\n")


main()
