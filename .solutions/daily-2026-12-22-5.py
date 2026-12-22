import heapq
import sys


def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    lo = []  # 작은 쪽 절반(부호를 뒤집어 최대 힙으로)
    hi = []  # 큰 쪽 절반(최소 힙)
    out = []
    pos = 1
    for _ in range(q):
        t = data[pos]
        pos += 1
        if t == b"1":
            x = int(data[pos])
            pos += 1
            if not lo or x <= -lo[0]:
                heapq.heappush(lo, -x)
            else:
                heapq.heappush(hi, x)
            if len(lo) > len(hi) + 1:
                heapq.heappush(hi, -heapq.heappop(lo))
            elif len(hi) > len(lo):
                heapq.heappush(lo, -heapq.heappop(hi))
        elif not lo:
            out.append("-1")
        elif t == b"2":
            out.append(str(-heapq.heappop(lo)))
            if len(hi) > len(lo):
                heapq.heappush(lo, -heapq.heappop(hi))
        else:
            out.append(str(-lo[0]))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
