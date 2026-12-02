#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    vector<int> dist(n + 1, -1);
    queue<int> q;
    dist[n] = 0;
    q.push(n);
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int v : adj[u])
            if (dist[v] < 0) { dist[v] = dist[u] + 1; q.push(v); }
    }
    if (dist[1] < 0) { cout << -1 << '\n'; return 0; }
    vector<int> path = {1};
    int cur = 1;
    while (cur != n) {
        int best = INT_MAX;
        for (int v : adj[cur])
            if (dist[v] == dist[cur] - 1) best = min(best, v);
        cur = best;
        path.push_back(cur);
    }
    cout << dist[1] << '\n';
    for (size_t i = 0; i < path.size(); i++) cout << (i ? " " : "") << path[i];
    cout << '\n';
    return 0;
}
