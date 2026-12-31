#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    long long len[3], price[3];
    for (int t = 0; t < 3; t++) cin >> len[t] >> price[t];
    vector<long long> d(n);
    for (auto &x : d) cin >> x;
    vector<long long> dp(n + 1, 0);
    int ptr[3] = {0, 0, 0};
    for (int i = 1; i <= n; i++) {
        long long best = LLONG_MAX;
        for (int t = 0; t < 3; t++) {
            long long start = d[i - 1] - len[t] + 1;
            while (d[ptr[t]] < start) ptr[t]++;
            best = min(best, dp[ptr[t]] + price[t]);
        }
        dp[i] = best;
    }
    cout << dp[n] << '\n';
    return 0;
}
