#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int R, C;
    cin >> R >> C;
    vector<string> g(R);
    for (auto& row : g) cin >> row;
    int sr = 0, sc = 0, er = 0, ec = 0;
    for (int i = 0; i < R; i++)
        for (int j = 0; j < C; j++) {
            if (g[i][j] == 'S') sr = i, sc = j;
            if (g[i][j] == 'E') er = i, ec = j;
        }
    auto open = [&](int i, int j) { return i >= 0 && i < R && j >= 0 && j < C && g[i][j] != '#'; };
    const int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};
    // stop[d][i][j]: 방향 d 로 미끄러져 멈추는 칸 (메모이제이션)
    vector<vector<vector<int>>> stop(4, vector<vector<int>>(R, vector<int>(C, -1)));
    function<int(int, int, int)> getStop = [&](int d, int i, int j) -> int {
        // 반복으로 끝까지 간 뒤 지나온 칸을 모두 채움
        vector<pair<int, int>> path;
        int ci = i, cj = j;
        int res;
        while (true) {
            if (stop[d][ci][cj] != -1) { res = stop[d][ci][cj]; break; }
            path.push_back({ci, cj});
            int ni = ci + dr[d], nj = cj + dc[d];
            if (!open(ni, nj)) { res = ci * C + cj; break; }
            ci = ni, cj = nj;
        }
        for (auto& p : path) stop[d][p.first][p.second] = res;
        return res;
    };
    vector<int> dist(R * C, -1);
    queue<int> q;
    dist[sr * C + sc] = 0;
    q.push(sr * C + sc);
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        int i = v / C, j = v % C;
        for (int d = 0; d < 4; d++) {
            int w = getStop(d, i, j);
            if (dist[w] == -1) {
                dist[w] = dist[v] + 1;
                q.push(w);
            }
        }
    }
    cout << dist[er * C + ec] << "\n";
    return 0;
}
