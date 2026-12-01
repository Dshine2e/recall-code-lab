#include <bits/stdc++.h>
using namespace std;
const long long MOD = 1000000007LL;

long long pw(long long b, long long e) {
    long long r = 1;
    b %= MOD;
    while (e) {
        if (e & 1) r = r * b % MOD;
        b = b * b % MOD;
        e >>= 1;
    }
    return r;
}

int main() {
    long long n, m, lo, hi;
    cin >> n >> m >> lo >> hi;
    long long rest = m - n * lo;
    if (rest < 0) { cout << 0 << '\n'; return 0; }
    long long w = hi - lo + 1;
    int top = (int)(rest + n);
    vector<long long> f(top + 1), fi(top + 1);
    f[0] = 1;
    for (int i = 1; i <= top; i++) f[i] = f[i - 1] * i % MOD;
    fi[top] = pw(f[top], MOD - 2);
    for (int i = top; i > 0; i--) fi[i - 1] = fi[i] * i % MOD;
    auto C = [&](long long a, long long b) -> long long {
        if (b < 0 || a < b || a < 0) return 0;
        return f[a] * fi[b] % MOD * fi[a - b] % MOD;
    };
    long long ans = 0;
    for (long long j = 0; j <= n && j * w <= rest; j++) {
        long long t = C(n, j) * C(rest - j * w + n - 1, n - 1) % MOD;
        if (j & 1) ans = (ans - t + MOD) % MOD;
        else ans = (ans + t) % MOD;
    }
    cout << ans << '\n';
    return 0;
}
