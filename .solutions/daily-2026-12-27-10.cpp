#include <bits/stdc++.h>
using namespace std;
int par[100005];
int f(int x) { while (par[x] != x) x = par[x] = par[par[x]]; return x; }
int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n, m; cin >> n >> m;
    vector<array<long long,4>> E(m);
    vector<vector<array<long long,3>>> adj(n + 1);
    for (auto &e : E) {
        cin >> e[0] >> e[1] >> e[2] >> e[3];
        adj[e[0]].push_back({e[1], e[2], e[3]});
        adj[e[1]].push_back({e[0], e[2], e[3]});
    }
    // 1단계(다른 방법): 경사가 낮은 길부터 이어 붙여 1 과 N 이 처음 이어지는 경사
    vector<int> ord(m); iota(ord.begin(), ord.end(), 0);
    sort(ord.begin(), ord.end(), [&](int a, int b) { return E[a][3] < E[b][3]; });
    for (int i = 1; i <= n; i++) par[i] = i;
    long long B = -1;
    for (int id : ord) {
        if (f(1) == f(n)) break;
        par[f(E[id][0])] = f(E[id][1]);
        B = E[id][3];
    }
    if (f(1) != f(n)) { cout << -1 << '\n'; return 0; }
    const long long INF = LLONG_MAX;
    vector<long long> dist(n + 1, INF);
    priority_queue<pair<long long,int>, vector<pair<long long,int>>, greater<>> pq;
    dist[1] = 0; pq.push({0, 1});
    while (!pq.empty()) {
        auto [c, u] = pq.top(); pq.pop();
        if (c > dist[u]) continue;
        for (auto &e : adj[u]) if (e[2] <= B && c + e[1] < dist[e[0]]) {
            dist[e[0]] = c + e[1]; pq.push({dist[e[0]], (int)e[0]});
        }
    }
    cout << B << ' ' << dist[n] << '\n';
}
