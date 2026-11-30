#include <bits/stdc++.h>
using namespace std;
// 2^k 조상 표와 그 구간의 가장 낮은 제한을 함께 들고 올라간다
int n, LOG;
vector<vector<pair<int,int>>> adj;
vector<vector<int>> up, mn;
vector<int> dep;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    adj.assign(n + 1, {});
    for (int i = 0; i < n - 1; i++) {
        int a, b, w;
        cin >> a >> b >> w;
        adj[a].push_back({b, w});
        adj[b].push_back({a, w});
    }
    LOG = 1;
    while ((1 << LOG) < n) LOG++;
    LOG++;
    up.assign(LOG, vector<int>(n + 1, 1));
    mn.assign(LOG, vector<int>(n + 1, INT_MAX));
    dep.assign(n + 1, 0);
    // 반복형 DFS
    vector<int> st = {1};
    vector<char> vis(n + 1, 0);
    vis[1] = 1;
    up[0][1] = 1;
    while (!st.empty()) {
        int v = st.back(); st.pop_back();
        for (auto [w, c] : adj[v]) {
            if (vis[w]) continue;
            vis[w] = 1;
            up[0][w] = v; mn[0][w] = c; dep[w] = dep[v] + 1;
            st.push_back(w);
        }
    }
    for (int k = 1; k < LOG; k++)
        for (int v = 1; v <= n; v++) {
            int m = up[k - 1][v];
            up[k][v] = up[k - 1][m];
            mn[k][v] = min(mn[k - 1][v], mn[k - 1][m]);
        }
    int q;
    cin >> q;
    string out;
    while (q--) {
        int u, v;
        cin >> u >> v;
        int a = u, b = v, best = INT_MAX;
        if (dep[a] < dep[b]) swap(a, b);
        for (int k = LOG - 1; k >= 0; k--)
            if (dep[a] - (1 << k) >= dep[b]) { best = min(best, mn[k][a]); a = up[k][a]; }
        if (a != b) {
            for (int k = LOG - 1; k >= 0; k--)
                if (up[k][a] != up[k][b]) {
                    best = min({best, mn[k][a], mn[k][b]});
                    a = up[k][a]; b = up[k][b];
                }
            best = min({best, mn[0][a], mn[0][b]});
            a = up[0][a];
        }
        int len = dep[u] + dep[v] - 2 * dep[a];
        out += to_string(best) + ' ' + to_string(len) + '\n';
    }
    cout << out;
}
