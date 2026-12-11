#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> g(n);
    for (auto &s : g) cin >> s;
    int sr = 0, sc = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            if (g[i][j] == 'S') { sr = i; sc = j; }
    // dist[r][c][켜진 색 묶음]
    vector<int> dist(n * m * 8, -1);
    auto id = [&](int r, int c, int k) { return (r * m + c) * 8 + k; };
    queue<array<int, 3>> q;
    dist[id(sr, sc, 0)] = 0;
    q.push({sr, sc, 0});
    int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};
    while (!q.empty()) {
        auto [r, c, k] = q.front();
        q.pop();
        int d = dist[id(r, c, k)];
        if (g[r][c] == 'E') { cout << d << '\n'; return 0; }
        for (int t = 0; t < 4; t++) {
            int nr = r + dr[t], nc = c + dc[t];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            char ch = g[nr][nc];
            if (ch == '#') continue;
            if (ch >= 'A' && ch <= 'C' && !(k >> (ch - 'A') & 1)) continue;
            int nk = k;
            if (ch >= 'a' && ch <= 'c') nk ^= 1 << (ch - 'a');
            int nid = id(nr, nc, nk);
            if (dist[nid] != -1) continue;
            dist[nid] = d + 1;
            q.push({nr, nc, nk});
        }
    }
    cout << -1 << '\n';
    return 0;
}
