import sys
MOD = 10**9 + 7
def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    qs = []
    mx = 1
    for i in range(q):
        n = int(data[1 + 3 * i]); m = int(data[2 + 3 * i]); k = int(data[3 + 3 * i])
        qs.append((n, m, k))
        if n + m > mx:
            mx = n + m
    fact = [1] * (mx + 1)
    for i in range(1, mx + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (mx + 1)
    inv[mx] = pow(fact[mx], MOD - 2, MOD)
    for i in range(mx, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    def C(a, b):
        if b < 0 or b > a:
            return 0
        return fact[a] * inv[b] % MOD * inv[a - b] % MOD
    out = []
    for n, m, k in qs:
        if m > n + k:
            out.append(0)
            continue
        seq = (C(n + m, m) - C(n + m, m - k - 1)) % MOD
        out.append(seq * fact[n] % MOD * fact[m] % MOD)
    sys.stdout.write('\n'.join(map(str, out)) + '\n')
main()
