#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int LOG = 17;
int n;
vector<vector<pair<int,int>>> adj;
vector<int> dep;
vector<ll> dist;
int up[LOG + 1][100005];
int lca(int a, int b) {
    if (dep[a] < dep[b]) swap(a, b);
    int diff = dep[a] - dep[b];
    for (int k = 0; k <= LOG; k++) if (diff >> k & 1) a = up[k][a];
    if (a == b) return a;
    for (int k = LOG; k >= 0; k--)
        if (up[k][a] != up[k][b]) { a = up[k][a]; b = up[k][b]; }
    return up[0][a];
}
ll d(int a, int b) { return dist[a] + dist[b] - 2 * dist[lca(a, b)]; }
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    adj.assign(n + 1, {});
    for (int i = 0; i < n - 1; i++) {
        int u, v, w;
        cin >> u >> v >> w;
        adj[u].push_back({v, w});
        adj[v].push_back({u, w});
    }
    dep.assign(n + 1, 0);
    dist.assign(n + 1, 0);
    vector<int> order, par(n + 1, 0);
    vector<bool> seen(n + 1, false);
    queue<int> q0;
    q0.push(1);
    seen[1] = true;
    par[1] = 1;
    while (!q0.empty()) {
        int u = q0.front(); q0.pop();
        for (auto [v, w] : adj[u]) if (!seen[v]) {
            seen[v] = true; par[v] = u; dep[v] = dep[u] + 1; dist[v] = dist[u] + w; q0.push(v);
        }
    }
    for (int v = 1; v <= n; v++) up[0][v] = par[v];
    for (int k = 1; k <= LOG; k++)
        for (int v = 1; v <= n; v++) up[k][v] = up[k - 1][up[k - 1][v]];
    int q;
    cin >> q;
    string out;
    while (q--) {
        int a, b, c;
        cin >> a >> b >> c;
        // 세 점까지 거리 합이 가장 작은 정점: 세 쌍의 공통 조상 후보 중 합이 가장 작은 것
        int cand[3] = {lca(a, b), lca(b, c), lca(a, c)};
        int best = -1;
        ll bs = LLONG_MAX;
        for (int x : cand) {
            ll s = d(x, a) + d(x, b) + d(x, c);
            if (s < bs) { bs = s; best = x; }
        }
        out += to_string(best) + " " + to_string(bs) + "\n";
    }
    cout << out;
}
