#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

struct Route { int to; ll s, p, d; };

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<Route>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int u, v;
        ll s, p, d;
        cin >> u >> v >> s >> p >> d;
        adj[u].push_back({v, s, p, d});
        adj[v].push_back({u, s, p, d});
    }
    const ll INF = LLONG_MAX;
    vector<ll> dist(n + 1, INF);
    priority_queue<pair<ll, int>, vector<pair<ll, int>>, greater<>> pq;
    dist[1] = 0;
    pq.push({0, 1});
    while (!pq.empty()) {
        auto [t, u] = pq.top(); pq.pop();
        if (t > dist[u]) continue;
        for (auto& e : adj[u]) {
            ll dep = t <= e.s ? e.s : e.s + (t - e.s + e.p - 1) / e.p * e.p;
            ll arr = dep + e.d;
            if (arr < dist[e.to]) {
                dist[e.to] = arr;
                pq.push({arr, e.to});
            }
        }
    }
    for (int i = 1; i <= n; i++) cout << (dist[i] == INF ? -1 : dist[i]) << (i < n ? ' ' : '\n');
    return 0;
}
