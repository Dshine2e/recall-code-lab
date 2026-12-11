#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<string> g;

vector<int> bfs(int sr, int sc) {
    vector<int> d(n * m, -1);
    queue<int> q;
    d[sr * m + sc] = 0;
    q.push(sr * m + sc);
    int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};
    while (!q.empty()) {
        int cur = q.front(); q.pop();
        int r = cur / m, c = cur % m;
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m || g[nr][nc] == '#') continue;
            int id = nr * m + nc;
            if (d[id] >= 0) continue;
            d[id] = d[cur] + 1;
            q.push(id);
        }
    }
    return d;
}

int main() {
    cin >> n >> m;
    g.resize(n);
    int ar = 0, ac = 0, br = 0, bc = 0;
    for (int i = 0; i < n; i++) {
        cin >> g[i];
        for (int j = 0; j < m; j++) {
            if (g[i][j] == 'A') { ar = i; ac = j; }
            if (g[i][j] == 'B') { br = i; bc = j; }
        }
    }
    vector<int> da = bfs(ar, ac), db = bfs(br, bc);
    int best = -1, cnt = 0;
    for (int i = 0; i < n * m; i++) {
        if (da[i] < 0 || db[i] < 0) continue;
        int t = max(da[i], db[i]);
        if (best < 0 || t < best) { best = t; cnt = 1; }
        else if (t == best) cnt++;
    }
    if (best < 0) cout << -1 << '\n';
    else cout << best << ' ' << cnt << '\n';
    return 0;
}
