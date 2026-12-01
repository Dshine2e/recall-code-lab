import sys
MOD = 1_000_000_007

def main():
    n, m, lo, hi = map(int, sys.stdin.read().split())
    rest = m - n * lo
    if rest < 0:
        print(0)
        return
    w = hi - lo + 1
    top = rest + n
    fact = [1] * (top + 1)
    for i in range(1, top + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (top + 1)
    inv[top] = pow(fact[top], MOD - 2, MOD)
    for i in range(top, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    def comb(a, b):
        if b < 0 or a < b:
            return 0
        return fact[a] * inv[b] % MOD * inv[a - b] % MOD

    ans = 0
    j = 0
    while j <= n and j * w <= rest:
        term = comb(n, j) * comb(rest - j * w + n - 1, n - 1) % MOD
        ans = (ans - term) % MOD if j % 2 else (ans + term) % MOD
        j += 1
    print(ans)

main()
