import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, target = int(data[0]), int(data[1])
    INF = float('inf')
    dp = [INF] * (target + 1)
    dp[0] = 0
    for i in range(n):
        v, c = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        # 개수 c 를 1, 2, 4, ... 와 나머지 묶음으로 나눠 각 묶음을 0/1 배낭 물건처럼 쓴다
        k = 1
        while c > 0:
            take = min(k, c)
            c -= take
            k *= 2
            w = v * take
            if w > target:
                continue
            for s in range(target, w - 1, -1):
                cand = dp[s - w] + take
                if cand < dp[s]:
                    dp[s] = cand
    print(dp[target] if dp[target] != INF else -1)

main()
