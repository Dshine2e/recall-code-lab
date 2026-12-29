#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, D;
    cin >> n >> D;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    vector<int> parent(n + 1, 0), order;
    order.reserve(n);
    queue<int> q;
    vector<bool> seen(n + 1, false);
    q.push(1);
    seen[1] = true;
    while (!q.empty()) {
        int v = q.front(); q.pop();
        order.push_back(v);
        for (int w : adj[v]) if (!seen[w]) { seen[w] = true; parent[w] = v; q.push(w); }
    }
    vector<int> height(n + 1, 0), hi(n + 1, -1), lo(n + 1, INT_MAX), kids(n + 1, 0);
    for (int i = n - 1; i >= 0; i--) {
        int v = order[i];
        if (kids[v] > 0) height[v] = hi[v] + 1;
        int p = parent[v];
        if (p) {
            kids[p]++;
            hi[p] = max(hi[p], height[v]);
            lo[p] = min(lo[p], height[v]);
        }
    }
    int cnt = 0, best = -1, bestV = -1;
    for (int v = 1; v <= n; v++) {
        if (kids[v] < 2) continue;
        int d = hi[v] - lo[v];
        if (d >= D) cnt++;
        if (d > best) { best = d; bestV = v; }
    }
    cout << cnt << "\n";
    if (bestV == -1) cout << -1 << "\n";
    else cout << bestV << " " << best << "\n";
    return 0;
}
