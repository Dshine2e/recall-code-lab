import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    passes = [(int(data[1 + 2 * t]), int(data[2 + 2 * t])) for t in range(3)]
    days = [int(x) for x in data[7:7 + n]]
    dp = [0] * (n + 1)  # dp[i] = 앞의 i 날을 모두 덮는 가장 적은 비용
    ptr = [0, 0, 0]     # ptr[t] = 정기권 t 의 첫날보다 앞선 여행 날 수
    for i in range(1, n + 1):
        d = days[i - 1]
        best = -1
        for t in range(3):
            length, price = passes[t]
            start = d - length + 1
            j = ptr[t]
            while days[j] < start:
                j += 1
            ptr[t] = j
            cand = dp[j] + price
            if best < 0 or cand < best:
                best = cand
        dp[i] = best
    print(dp[n])


main()
