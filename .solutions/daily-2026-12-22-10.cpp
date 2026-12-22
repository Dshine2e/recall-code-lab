#include <bits/stdc++.h>
using namespace std;

int main() {
    int R, C, O;
    cin >> R >> C >> O;
    vector<string> g(R);
    for (auto &row : g) cin >> row;
    int sr = 0, sc = 0;
    for (int i = 0; i < R; i++)
        for (int j = 0; j < C; j++)
            if (g[i][j] == 'S') sr = i, sc = j;
    // dist[i][j][o] : (i, j) 에 남은 산소 o 로 서 있는 상태까지의 최소 이동 수
    vector<int> dist(R * C * (O + 1), -1);
    auto id = [&](int i, int j, int o) { return (i * C + j) * (O + 1) + o; };
    queue<tuple<int, int, int>> q;
    dist[id(sr, sc, O)] = 0;
    q.push({sr, sc, O});
    const int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};
    while (!q.empty()) {
        auto [i, j, o] = q.front();
        q.pop();
        int d = dist[id(i, j, o)];
        if (g[i][j] == 'E') {
            cout << d << "\n";
            return 0;
        }
        for (int t = 0; t < 4; t++) {
            int ni = i + dr[t], nj = j + dc[t];
            if (ni < 0 || nj < 0 || ni >= R || nj >= C || g[ni][nj] == '#') continue;
            int no;
            if (g[ni][nj] == '~') {
                if (o == 0) continue;
                no = o - 1;
            } else {
                no = O;
            }
            int k = id(ni, nj, no);
            if (dist[k] == -1) {
                dist[k] = d + 1;
                q.push({ni, nj, no});
            }
        }
    }
    cout << -1 << "\n";
    return 0;
}
