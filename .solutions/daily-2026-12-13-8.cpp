#include <bits/stdc++.h>
using namespace std;

int n;
vector<vector<int>> adj;

vector<int> bfs(int src) {
    vector<int> d(n + 1, -1);
    d[src] = 0;
    vector<int> q = {src};
    for (size_t h = 0; h < q.size(); h++) {
        int u = q[h];
        for (int v : adj[u])
            if (d[v] < 0) { d[v] = d[u] + 1; q.push_back(v); }
    }
    return d;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int m, s, t;
    cin >> n >> m >> s >> t;
    adj.assign(n + 1, {});
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> ds = bfs(s);
    if (ds[t] < 0) { cout << -1 << '\n'; return 0; }
    vector<int> dt = bfs(t);
    int D = ds[t];
    vector<int> layer(D + 1, 0), on;
    for (int v = 1; v <= n; v++)
        if (ds[v] >= 0 && dt[v] >= 0 && ds[v] + dt[v] == D) { on.push_back(v); layer[ds[v]]++; }
    cout << D << '\n' << on.size() << '\n';
    bool first = true;
    for (int v : on)
        if (layer[ds[v]] == 1) { cout << (first ? "" : " ") << v; first = false; }
    cout << '\n';
    return 0;
}
