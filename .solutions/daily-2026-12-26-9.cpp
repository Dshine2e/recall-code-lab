#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<vector<long long>> d(n + 1, vector<long long>(n + 1));
    for (auto& row : d)
        for (auto& x : row) cin >> x;
    vector<int> pre(n + 1, 0);  // 1-based 지점 번호, 비트 i-1
    for (int i = 1; i <= n; i++) {
        int k;
        cin >> k;
        while (k--) {
            int p;
            cin >> p;
            pre[i] |= 1 << (p - 1);
        }
    }
    const long long INF = LLONG_MAX / 4;
    int S = 1 << n;
    vector<vector<long long>> cost(S, vector<long long>(n, INF));
    vector<vector<long long>> ways(S, vector<long long>(n, 0));
    for (int i = 0; i < n; i++)
        if (pre[i + 1] == 0) { cost[1 << i][i] = d[0][i + 1]; ways[1 << i][i] = 1; }
    for (int mask = 1; mask < S; mask++)
        for (int last = 0; last < n; last++) {
            if (cost[mask][last] >= INF) continue;
            for (int j = 0; j < n; j++) {
                if (mask >> j & 1) continue;
                if ((pre[j + 1] & mask) != pre[j + 1]) continue;
                int nm = mask | 1 << j;
                long long nc = cost[mask][last] + d[last + 1][j + 1];
                if (nc < cost[nm][j]) { cost[nm][j] = nc; ways[nm][j] = ways[mask][last]; }
                else if (nc == cost[nm][j]) ways[nm][j] += ways[mask][last];
            }
        }
    long long best = INF, cnt = 0;
    for (int last = 0; last < n; last++) {
        if (cost[S - 1][last] >= INF) continue;
        long long c = cost[S - 1][last] + d[last + 1][0];
        if (c < best) { best = c; cnt = ways[S - 1][last]; }
        else if (c == best) cnt += ways[S - 1][last];
    }
    if (best >= INF) cout << -1 << "\n";
    else cout << best << " " << cnt << "\n";
}
