import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.read().split()
    k = int(data[0])
    s = data[1]
    n = len(s)
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        d = ord(s[i - 1]) - 48
        v = 0
        if 1 <= d <= k:
            v = dp[i - 1]
        if i >= 2 and s[i - 2] != "0":
            two = (ord(s[i - 2]) - 48) * 10 + d
            if two <= k:
                v += dp[i - 2]
        dp[i] = v % MOD
    print(dp[n])


main()
