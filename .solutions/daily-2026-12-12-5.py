import sys
import heapq


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    s = data[1:1 + 2 * n:2]
    e = data[2:2 + 2 * n:2]
    s = list(map(int, s))
    e = list(map(int, e))
    order = sorted(range(n), key=lambda i: (s[i], i))
    busy = []   # (끝나는 시각, 방 번호)
    free = []   # 빈 방 번호
    rooms = 0
    ans = [0] * n
    for i in order:
        while busy and busy[0][0] <= s[i]:
            heapq.heappush(free, heapq.heappop(busy)[1])
        if free:
            r = heapq.heappop(free)
        else:
            rooms += 1
            r = rooms
        ans[i] = r
        heapq.heappush(busy, (e[i], r))
    print(rooms)
    print(" ".join(map(str, ans)))


main()
