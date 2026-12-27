#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<int>> g(n + 1);
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    vector<int> sh(k);
    for (auto &x : sh) cin >> x;
    // 거리와 대피소 번호를 함께 비교: 같은 거리에서 더 작은 번호가 오면 고친다(층별로 처리)
    vector<int> dist(n + 1, -1), own(n + 1, INT_MAX);
    vector<int> cur;
    for (int s : sh) { dist[s] = 0; own[s] = s; cur.push_back(s); }
    int d = 0;
    while (!cur.empty()) {
        vector<int> nxt;
        for (int u : cur)
            for (int v : g[u]) {
                if (dist[v] == -1) { dist[v] = d + 1; own[v] = own[u]; nxt.push_back(v); }
                else if (dist[v] == d + 1 && own[u] < own[v]) own[v] = own[u];
            }
        cur.swap(nxt);
        d++;
    }
    string out;
    for (int i = 1; i <= n; i++) {
        if (dist[i] == -1) out += "-1\n";
        else out += to_string(dist[i]) + " " + to_string(own[i]) + "\n";
    }
    cout << out;
    return 0;
}
