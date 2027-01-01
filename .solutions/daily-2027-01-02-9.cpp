#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<ll, ll> P;  // (length, roads)

int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    vector<vector<pair<int, ll>>> g(n), rg(n);
    for (int i = 0; i < m; i++) {
        int u, v; ll w;
        if (scanf("%d %d %lld", &u, &v, &w) != 3) return 0;
        u--; v--;
        g[u].push_back({v, w});
    }
    const P INF = {LLONG_MAX, LLONG_MAX};
    P best = INF;
    for (int s = 0; s < n; s++) {
        // Dijkstra from s with lexicographic (length, roads); cycle = dist[u] + edge(u -> s)
        vector<P> dist(n, INF);
        priority_queue<pair<P, int>, vector<pair<P, int>>, greater<pair<P, int>>> pq;
        dist[s] = {0, 0};
        pq.push({dist[s], s});
        P cyc = INF;
        while (!pq.empty()) {
            auto [du, u] = pq.top(); pq.pop();
            if (du != dist[u]) continue;
            for (auto [v, w] : g[u]) {
                P nd = {du.first + w, du.second + 1};
                if (v == s) { cyc = min(cyc, nd); continue; }
                if (nd < dist[v]) { dist[v] = nd; pq.push({nd, v}); }
            }
        }
        if (cyc == INF) printf("-1\n");
        else printf("%lld %lld\n", cyc.first, cyc.second);
        best = min(best, cyc);
    }
    if (best == INF) printf("-1\n");
    else printf("%lld %lld\n", best.first, best.second);
    return 0;
}
