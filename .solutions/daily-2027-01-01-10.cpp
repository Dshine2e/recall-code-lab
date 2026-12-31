#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, K;
    cin >> n >> m >> K;
    vector<vector<int>> g(n, vector<int>(m));
    for (auto &row : g) for (auto &x : row) cin >> x;
    const long long NEG = LLONG_MIN / 4;
    // dp[i][j][k]: 건너뛰기를 k 번 이하로 써서 (i, j) 에 왔을 때 최대 합
    vector<vector<vector<long long>>> dp(n, vector<vector<long long>>(m, vector<long long>(K + 1, NEG)));
    for (int k = 0; k <= K; k++) dp[0][0][k] = g[0][0];
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (i == 0 && j == 0) continue;
            for (int k = 0; k <= K; k++) {
                long long best = NEG;
                if (i > 0) best = max(best, dp[i - 1][j][k]);
                if (j > 0) best = max(best, dp[i][j - 1][k]);
                if (k > 0) {
                    if (i > 1) best = max(best, dp[i - 2][j][k - 1]);
                    if (j > 1) best = max(best, dp[i][j - 2][k - 1]);
                }
                if (best > NEG) dp[i][j][k] = best + g[i][j];
            }
        }
    }
    cout << dp[n - 1][m - 1][K] << "\n";
    return 0;
}
