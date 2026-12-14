import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    a = [int(x) for x in data[2:2 + n]]
    suf = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suf[i] = suf[i + 1] + a[i]
    dp = [0] * (n + 1)
    val = [0] * (n + 1)  # val[t] = suf[t] + dp[t]
    val[n] = 0
    dq = deque([n])  # val 이 오름차순인 위치들
    for i in range(n - 1, -1, -1):
        while dq[0] > i + k:
            dq.popleft()
        dp[i] = suf[i] - val[dq[0]]
        val[i] = suf[i] + dp[i]
        while dq and val[dq[-1]] >= val[i]:
            dq.pop()
        dq.append(i)
    total = suf[0]
    first = (total + dp[0]) // 2
    print(first, total - first)


main()
