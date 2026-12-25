#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int r, c;
    cin >> r >> c;
    vector<string> g(r);
    int sr = 0, sc = 0, er = 0, ec = 0;
    for (int i = 0; i < r; i++) {
        cin >> g[i];
        for (int j = 0; j < c; j++) {
            if (g[i][j] == 'S') { sr = i; sc = j; }
            if (g[i][j] == 'E') { er = i; ec = j; }
        }
    }
    const int dr[4] = {1, 0, 0, -1}, dc[4] = {0, -1, 1, 0};
    const char name[4] = {'D', 'L', 'R', 'U'};
    vector<vector<int>> dist(r, vector<int>(c, -1));
    queue<pair<int, int>> q;
    dist[er][ec] = 0;
    q.push({er, ec});
    while (!q.empty()) {
        auto [y, x] = q.front();
        q.pop();
        for (int k = 0; k < 4; k++) {
            int ny = y + dr[k], nx = x + dc[k];
            if (ny < 0 || ny >= r || nx < 0 || nx >= c) continue;
            if (g[ny][nx] == '#' || dist[ny][nx] >= 0) continue;
            dist[ny][nx] = dist[y][x] + 1;
            q.push({ny, nx});
        }
    }
    if (dist[sr][sc] < 0) { cout << -1 << "\n"; return 0; }
    string path;
    int y = sr, x = sc;
    while (y != er || x != ec) {
        for (int k = 0; k < 4; k++) {
            int ny = y + dr[k], nx = x + dc[k];
            if (ny < 0 || ny >= r || nx < 0 || nx >= c) continue;
            if (dist[ny][nx] == dist[y][x] - 1 && g[ny][nx] != '#') {
                path += name[k];
                y = ny; x = nx;
                break;
            }
        }
    }
    cout << path.size() << "\n" << path << "\n";
}
