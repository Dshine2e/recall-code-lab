import sys


def main():
    s = sys.stdin.read().split()[0]
    n = len(s)
    pair = {"(": ")", "[": "]", "{": "}"}
    closers = set(")]}")

    def ok(a, b):
        if a == "?":
            return b == "?" or b in closers
        if a in pair:
            return b == "?" or b == pair[a]
        return False

    # dp[i][j] : s[i..j-1] 에서 남길 수 있는 가장 긴 올바른 괄호 부분 수열 (j = i 이면 0)
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        row = dp[i]
        inner = dp[i + 1]
        a = s[i]
        partners = [k for k in range(i + 1, n) if ok(a, s[k])]
        for j in range(i + 1, n + 1):
            best = inner[j]
            for k in partners:
                if k >= j:
                    break
                v = 2 + inner[k] + dp[k + 1][j]
                if v > best:
                    best = v
            row[j] = best
    print(dp[0][n])


main()
