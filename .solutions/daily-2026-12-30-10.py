import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    a = list(map(int, data[2:2 + n]))
    pre = [0] * (n + 1)
    for i in range(n):
        pre[i + 1] = pre[i] + a[i]
    dq = deque()  # 누적 합 위치, 누적 합이 커지는 순
    best = n + 1
    best_l = -1
    for r in range(n + 1):
        while dq and pre[r] - pre[dq[0]] >= k:
            l = dq.popleft()
            length = r - l
            if length < best or (length == best and l < best_l):
                best = length
                best_l = l
        while dq and pre[dq[-1]] >= pre[r]:
            dq.pop()
        dq.append(r)
    if best_l == -1:
        print(-1)
        return
    cnt = 0
    for l in range(0, n - best + 1):
        if pre[l + best] - pre[l] >= k:
            cnt += 1
    print(best, best_l + 1, cnt)


main()
