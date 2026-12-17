#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    const long long MOD = 1000000007LL;
    int n, m;
    cin >> n >> m;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> color(n + 1, -1);
    long long total = 0, ways = 1;
    for (int s = 1; s <= n; s++) {
        if (color[s] != -1) continue;
        color[s] = 0;
        int cnt[2] = {1, 0};
        queue<int> q;
        q.push(s);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            for (int v : adj[u]) {
                if (color[v] == -1) {
                    color[v] = color[u] ^ 1;
                    cnt[color[v]]++;
                    q.push(v);
                } else if (color[v] == color[u]) {
                    cout << -1 << "\n";
                    return 0;
                }
            }
        }
        total += max(cnt[0], cnt[1]);
        if (cnt[0] == cnt[1]) ways = ways * 2 % MOD;
    }
    cout << total << "\n" << ways << "\n";
    return 0;
}
