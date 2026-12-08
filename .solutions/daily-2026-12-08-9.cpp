#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> p(n + 1);
    for (int i = 1; i <= n; i++) cin >> p[i];
    vector<vector<pair<int, int>>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b, w;
        cin >> a >> b >> w;
        adj[a].push_back({b, w});
        adj[b].push_back({a, w});
    }
    // BFS 순서로 부모 구하기
    vector<int> par(n + 1, 0), order;
    vector<ll> pw(n + 1, 0);
    order.reserve(n);
    vector<char> vis(n + 1, 0);
    vis[1] = 1;
    order.push_back(1);
    for (size_t h = 0; h < order.size(); h++) {
        int u = order[h];
        for (auto [v, w] : adj[u]) {
            if (vis[v]) continue;
            vis[v] = 1;
            par[v] = u;
            pw[v] = w;
            order.push_back(v);
        }
    }
    vector<ll> sub(p), down(n + 1, 0);
    for (int i = n - 1; i >= 1; i--) {
        int u = order[i];
        sub[par[u]] += sub[u];
        down[par[u]] += down[u] + sub[u] * pw[u];
    }
    ll total = sub[1];
    vector<ll> cost(n + 1);
    cost[1] = down[1];
    for (int i = 1; i < n; i++) {
        int u = order[i];
        cost[u] = cost[par[u]] + pw[u] * (total - 2 * sub[u]);
    }
    int best = 1;
    for (int v = 2; v <= n; v++)
        if (cost[v] < cost[best]) best = v;
    string out = to_string(cost[best]) + " " + to_string(best) + "\n";
    for (int v = 1; v <= n; v++) {
        if (v > 1) out += ' ';
        out += to_string(cost[v]);
    }
    out += '\n';
    cout << out;
    return 0;
}
