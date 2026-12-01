#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> st(k);
    for (auto &x : st) cin >> x;
    sort(st.begin(), st.end());
    // 층마다 담당 소방서 번호가 오름차순이 되도록 작은 번호부터 넣는다
    vector<int> dist(n + 1, -1), own(n + 1, -1);
    queue<int> q;
    for (int s : st) {
        if (dist[s] == 0) continue;
        dist[s] = 0;
        own[s] = s;
        q.push(s);
    }
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : adj[u]) {
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                own[v] = own[u];
                q.push(v);
            }
        }
    }
    string out;
    for (int i = 1; i <= n; i++) {
        out += to_string(own[i]);
        out += ' ';
        out += to_string(dist[i]);
        out += '\n';
    }
    cout << out;
    return 0;
}
