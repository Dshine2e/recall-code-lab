#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    const long long INF = 1e18;
    vector<vector<long long>> d(n, vector<long long>(n, INF));
    vector<vector<long long>> direct(n, vector<long long>(n, INF));
    vector<vector<int>> directCnt(n, vector<int>(n, 0));
    for (int i = 0; i < n; i++) d[i][i] = 0;
    vector<array<int, 3>> e(m);
    for (auto& x : e) {
        scanf("%d %d %d", &x[0], &x[1], &x[2]);
        x[0]--; x[1]--;
        int u = x[0], v = x[1];
        if (x[2] < direct[u][v]) { direct[u][v] = direct[v][u] = x[2]; directCnt[u][v] = directCnt[v][u] = 1; }
        else if (x[2] == direct[u][v]) { directCnt[u][v]++; directCnt[v][u]++; }
        d[u][v] = d[v][u] = min(d[u][v], (long long)x[2]);
    }
    for (int k = 0; k < n; k++)
        for (int i = 0; i < n; i++) {
            if (d[i][k] >= INF) continue;
            for (int j = 0; j < n; j++)
                if (d[i][k] + d[k][j] < d[i][j]) d[i][j] = d[i][k] + d[k][j];
        }
    vector<int> ans;
    for (int i = 0; i < m; i++) {
        int u = e[i][0], v = e[i][1];
        long long w = e[i][2];
        bool ok = false;
        if (w > d[u][v]) ok = true;
        else if (w == direct[u][v] && directCnt[u][v] >= 2) ok = true;
        else {
            for (int k = 0; k < n && !ok; k++)
                if (k != u && k != v && d[u][k] < INF && d[k][v] < INF && d[u][k] + d[k][v] == w) ok = true;
        }
        if (ok) ans.push_back(i + 1);
    }
    printf("%d\n", (int)ans.size());
    for (size_t i = 0; i < ans.size(); i++) printf("%d%c", ans[i], i + 1 == ans.size() ? '\n' : ' ');
}
