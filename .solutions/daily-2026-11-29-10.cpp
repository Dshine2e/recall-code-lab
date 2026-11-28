#include <bits/stdc++.h>
using namespace std;
int main() {
    int R, C, P;
    cin >> R >> C >> P;
    vector<string> g(R);
    for (auto& row : g) cin >> row;
    int sr = 0, sc = 0;
    for (int i = 0; i < R; i++)
        for (int j = 0; j < C; j++)
            if (g[i][j] == 'S') { sr = i; sc = j; }
    // dist[i][j][phase]
    vector<int> dist(R * C * P, -1);
    auto id = [&](int i, int j, int ph) { return (i * C + j) * P + ph; };
    queue<array<int, 3>> q;
    dist[id(sr, sc, 0)] = 0;
    q.push({sr, sc, 0});
    int dr[5] = {0, -1, 1, 0, 0}, dc[5] = {0, 0, 0, -1, 1};
    while (!q.empty()) {
        auto [i, j, ph] = q.front(); q.pop();
        int t = dist[id(i, j, ph)];
        if (g[i][j] == 'E') { cout << t << "\n"; return 0; }
        int np = (ph + 1) % P;
        for (int d = 0; d < 5; d++) {
            int ni = i + dr[d], nj = j + dc[d];
            if (ni < 0 || nj < 0 || ni >= R || nj >= C) continue;
            char ch = g[ni][nj];
            if (ch == '#') continue;
            if (isdigit((unsigned char)ch) && ch - '0' == np) continue;
            int k = id(ni, nj, np);
            if (dist[k] != -1) continue;
            dist[k] = t + 1;
            q.push({ni, nj, np});
        }
    }
    cout << -1 << "\n";
}
