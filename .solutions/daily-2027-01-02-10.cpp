#include <bits/stdc++.h>
using namespace std;

int main() {
    int R, C, K;
    cin >> R >> C >> K;
    vector<string> g(R);
    for (auto &row : g) cin >> row;
    // dist[x][y][u], u = consecutive thin-ice cells just stepped on
    vector<vector<vector<int>>> dist(R, vector<vector<int>>(C, vector<int>(K + 1, -1)));
    int sx = 0, sy = 0, tx = 0, ty = 0;
    for (int i = 0; i < R; i++)
        for (int j = 0; j < C; j++) {
            if (g[i][j] == 'S') { sx = i; sy = j; }
            if (g[i][j] == 'T') { tx = i; ty = j; }
        }
    queue<array<int, 3>> q;
    dist[sx][sy][0] = 0;
    q.push({sx, sy, 0});
    const int dx[4] = {1, -1, 0, 0}, dy[4] = {0, 0, 1, -1};
    while (!q.empty()) {
        auto [x, y, u] = q.front(); q.pop();
        for (int dir = 0; dir < 4; dir++) {
            int nx = x + dx[dir], ny = y + dy[dir];
            if (nx < 0 || ny < 0 || nx >= R || ny >= C || g[nx][ny] == '#') continue;
            int nu = (g[nx][ny] == '*') ? u + 1 : 0;
            if (nu > K || dist[nx][ny][nu] != -1) continue;
            dist[nx][ny][nu] = dist[x][y][u] + 1;
            q.push({nx, ny, nu});
        }
    }
    int best = -1, cells = 0;
    for (int u = 0; u <= K; u++)
        if (dist[tx][ty][u] != -1 && (best == -1 || dist[tx][ty][u] < best)) best = dist[tx][ty][u];
    for (int i = 0; i < R; i++)
        for (int j = 0; j < C; j++) {
            bool any = false;
            for (int u = 0; u <= K; u++) if (dist[i][j][u] != -1) any = true;
            if (any) cells++;
        }
    cout << best << "\n" << cells << "\n";
    return 0;
}
