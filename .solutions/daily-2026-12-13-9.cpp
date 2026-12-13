#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;

long long power(long long b, long long e) {
    long long r = 1;
    b %= MOD;
    while (e > 0) {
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
    vector<pair<int, int>> qs(q);
    int m = 0;
    for (auto& [n, k] : qs) { cin >> n >> k; m = max(m, n); }
    vector<long long> fact(m + 1, 1), inv(m + 1, 1), der(m + 1, 0);
    for (int i = 1; i <= m; i++) fact[i] = fact[i - 1] * i % MOD;
    inv[m] = power(fact[m], MOD - 2);
    for (int i = m; i > 0; i--) inv[i - 1] = inv[i] * i % MOD;
    der[0] = 1;
    for (int i = 2; i <= m; i++) der[i] = (long long)(i - 1) * ((der[i - 1] + der[i - 2]) % MOD) % MOD;
    string out;
    for (auto [n, k] : qs) {
        long long c = fact[n] * inv[k] % MOD * inv[n - k] % MOD;
        out += to_string(c * der[n - k] % MOD) + '\n';
    }
    cout << out;
    return 0;
}
