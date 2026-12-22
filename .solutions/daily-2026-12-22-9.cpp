#include <bits/stdc++.h>
using namespace std;

// 정점마다 다익스트라를 돌려, 돌아오는 간선 (u → s) 로 닫히는 가장 짧은 순환을 구한다
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<pair<int, long long>>> g(n);
    vector<vector<pair<int, long long>>> rg(n);  // s 로 들어오는 간선
    for (int i = 0; i < m; i++) {
        int u, v;
        long long w;
        cin >> u >> v >> w;
        u--, v--;
        g[u].push_back({v, w});
        rg[v].push_back({u, w});
    }
    const long long INF = LLONG_MAX / 4;
    vector<long long> ans(n, INF);
    vector<long long> dist(n);
    for (int s = 0; s < n; s++) {
        fill(dist.begin(), dist.end(), INF);
        dist[s] = 0;
        priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> pq;
        pq.push({0, s});
        while (!pq.empty()) {
            auto [du, u] = pq.top();
            pq.pop();
            if (du != dist[u]) continue;
            for (auto [v, w] : g[u])
                if (du + w < dist[v]) {
                    dist[v] = du + w;
                    pq.push({dist[v], v});
                }
        }
        for (auto [u, w] : rg[s])
            if (dist[u] < INF) ans[s] = min(ans[s], dist[u] + w);
    }
    long long best = *min_element(ans.begin(), ans.end());
    cout << (best >= INF ? -1LL : best) << "\n";
    for (int v = 0; v < n; v++) cout << (ans[v] >= INF ? -1LL : ans[v]) << (v + 1 < n ? ' ' : '\n');
    return 0;
}
