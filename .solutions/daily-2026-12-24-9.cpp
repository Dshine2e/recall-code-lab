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
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    vector<array<long long, 3>> qs(q);
    long long mx = 1;
    for (auto& x : qs) {
        cin >> x[0] >> x[1] >> x[2];
        mx = max(mx, x[0] + x[1]);
    }
    vector<long long> f(mx + 1), fi(mx + 1);
    f[0] = 1;
    for (long long i = 1; i <= mx; i++) f[i] = f[i - 1] * i % MOD;
    fi[mx] = pw(f[mx], MOD - 2);
    for (long long i = mx; i > 0; i--) fi[i - 1] = fi[i] * i % MOD;
    auto C = [&](long long a, long long b) -> long long {
        if (b < 0 || b > a) return 0;
        return f[a] * fi[b] % MOD * fi[a - b] % MOD;
    };
    string out;
    for (auto& x : qs) {
        long long n = x[0], m = x[1], k = x[2];
        long long ans = 0;
        if (m <= n + k) {
            long long s = (C(n + m, m) - C(n + m, m - k - 1) + MOD) % MOD;
            ans = s * f[n] % MOD * f[m] % MOD;
        }
        out += to_string(ans);
        out += '\n';
    }
    cout << out;
}
