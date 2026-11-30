#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int r, c;
    cin >> r >> c;
    vector<string> g(r);
    for (auto& s : g) cin >> s;
    vector<vector<int>> dp(r + 1, vector<int>(c + 1, 0));
    int best = 0;
    long long cnt = 0;
    for (int i = 1; i <= r; i++)
        for (int j = 1; j <= c; j++) {
            if (g[i - 1][j - 1] != '.') continue;
            dp[i][j] = min({dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]}) + 1;
            if (dp[i][j] > best) { best = dp[i][j]; cnt = 1; }
            else if (dp[i][j] == best) cnt++;
        }
    cout << best << ' ' << (best ? cnt : 0) << '\n';
}
