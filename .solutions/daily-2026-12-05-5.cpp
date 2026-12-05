#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const long long MOD = 1000000007LL;
    int n;
    cin >> n;
    vector<int> a(n);
    for (auto &v : a) cin >> v;
    int m = *max_element(a.begin(), a.end());
    vector<int> spf(m + 1, 0);
    for (int i = 2; i <= m; i++) {
        if (spf[i] == 0) {
            for (long long j = i; j <= m; j += i)
                if (spf[j] == 0) spf[j] = i;
        }
    }
    vector<long long> cnt(m + 1, 0);
    for (int x : a) {
        while (x > 1) {
            int p = spf[x];
            x /= p;
            cnt[p]++;
        }
    }
    long long ans = 1;
    int kinds = 0;
    for (int p = 2; p <= m; p++) {
        if (cnt[p] > 0) {
            kinds++;
            ans = ans * ((cnt[p] + 1) % MOD) % MOD;
        }
    }
    cout << kinds << ' ' << ans << '\n';
}
