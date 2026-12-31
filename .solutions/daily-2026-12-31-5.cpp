#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int R, C;
    cin >> R >> C;
    vector<string> g(R);
    for (auto &s : g) cin >> s;
    vector<vector<int>> dist(R, vector<int>(C, -1));
    queue<pair<int, int>> q;
    dist[0][0] = 0;
    q.push({0, 0});
    int dy[4] = {-1, 1, 0, 0}, dx[4] = {0, 0, -1, 1};
    while (!q.empty()) {
        auto [y, x] = q.front();
        q.pop();
        int k = g[y][x] - '0';
        if (k == 0) continue;
        for (int d = 0; d < 4; d++) {
            int ny = y + dy[d] * k, nx = x + dx[d] * k;
            if (ny < 0 || ny >= R || nx < 0 || nx >= C || dist[ny][nx] >= 0) continue;
            dist[ny][nx] = dist[y][x] + 1;
            q.push({ny, nx});
        }
    }
    long long unreached = 0;
    for (auto &row : dist)
        for (int v : row)
            if (v < 0) unreached++;
    cout << dist[R - 1][C - 1] << '\n' << unreached << '\n';
    return 0;
}
