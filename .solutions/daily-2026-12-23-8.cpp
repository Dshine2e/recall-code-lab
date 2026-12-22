#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    long long m, s, t, a, b;
    int k;
    cin >> m >> s >> t >> a >> b >> k;
    vector<int> dist(m + 1, -1);
    for (int i = 0; i < k; i++) { int x; cin >> x; dist[x] = -2; }
    queue<long long> q;
    dist[s] = 0;
    q.push(s);
    while (!q.empty()) {
        long long u = q.front(); q.pop();
        if (u == t) break;
        long long nxt[3] = {u + a, u - b, u * 2};
        for (long long v : nxt)
            if (v >= 1 && v <= m && dist[v] == -1) { dist[v] = dist[u] + 1; q.push(v); }
    }
    cout << dist[t] << "\n";
}
