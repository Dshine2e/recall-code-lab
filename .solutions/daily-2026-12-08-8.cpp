#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, s, t;
    cin >> n >> m >> s >> t;
    vector<vector<int>> lines(m), at(n + 1);
    for (int j = 0; j < m; j++) {
        int k;
        cin >> k;
        lines[j].resize(k);
        for (auto& v : lines[j]) {
            cin >> v;
            at[v].push_back(j);
        }
    }
    if (s == t) { cout << 0 << "\n"; return 0; }
    // 정점: 역 1..n, 노선 n+1..n+m. 노선으로 들어갈 때만 1 증가
    vector<int> d(n + m + 1, -1);
    deque<int> q;
    d[s] = 0;
    q.push_back(s);
    while (!q.empty()) {
        int u = q.front(); q.pop_front();
        if (u <= n) {
            for (int j : at[u]) {
                int w = n + 1 + j;
                if (d[w] == -1) { d[w] = d[u] + 1; q.push_back(w); }
            }
        } else {
            for (int v : lines[u - n - 1]) {
                if (d[v] == -1) { d[v] = d[u]; q.push_back(v); }
            }
        }
    }
    cout << d[t] << "\n";
    return 0;
}
