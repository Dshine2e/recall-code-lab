import sys

MOD = 10**9 + 7

def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    qs = [(int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(q)]
    m = max(n for n, _ in qs)
    fact = [1] * (m + 1)
    for i in range(1, m + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (m + 1)
    inv[m] = pow(fact[m], MOD - 2, MOD)
    for i in range(m, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    der = [0] * (m + 1)
    der[0] = 1
    for i in range(2, m + 1):
        der[i] = (i - 1) * (der[i - 1] + der[i - 2]) % MOD
    out = []
    for n, k in qs:
        c = fact[n] * inv[k] % MOD * inv[n - k] % MOD
        out.append(c * der[n - k] % MOD)
    sys.stdout.write("\n".join(map(str, out)) + "\n")

main()
