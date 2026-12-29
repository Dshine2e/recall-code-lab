#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, r;
    long long t;
    cin >> n >> m >> r >> t;
    vector<vector<long long>> P(n + 1, vector<long long>(m + 1, 0));
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++) {
            long long v;
            cin >> v;
            P[i][j] = v + P[i - 1][j] + P[i][j - 1] - P[i - 1][j - 1];
        }
    long long cnt = 0, best = -1;
    int bi = 0, bj = 0;
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++) {
            int a = max(1, i - r), b = min(n, i + r);
            int c = max(1, j - r), d = min(m, j + r);
            long long s = P[b][d] - P[a - 1][d] - P[b][c - 1] + P[a - 1][c - 1];
            if (s >= t) cnt++;
            if (s > best) { best = s; bi = i; bj = j; }
        }
    cout << cnt << "\n" << best << " " << bi << " " << bj << "\n";
    return 0;
}
