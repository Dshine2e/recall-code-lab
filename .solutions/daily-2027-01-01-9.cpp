#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<long long> h(n + 2, 0), pre(n + 2, 0);
    for (int i = 1; i <= n; i++) { cin >> h[i]; pre[i] = pre[i - 1] + h[i]; }
    // dp[l][r], 1-based, dp[l][l-1] = 0
    vector<vector<long long>> dp(n + 2, vector<long long>(n + 2, 0));
    for (int len = 1; len <= n; len++) {
        for (int l = 1; l + len - 1 <= n; l++) {
            int r = l + len - 1;
            long long best = LLONG_MAX;
            for (int k = l; k <= r; k++) best = min(best, dp[l][k - 1] + dp[k + 1][r]);
            dp[l][r] = best + pre[r] - pre[l - 1];
        }
    }
    long long ans = dp[1][n];
    int first = -1;
    for (int k = 1; k <= n; k++) {
        if (dp[1][k - 1] + dp[k + 1][n] + pre[n] == ans) { first = k; break; }
    }
    cout << ans << "\n" << first << "\n";
    return 0;
}
