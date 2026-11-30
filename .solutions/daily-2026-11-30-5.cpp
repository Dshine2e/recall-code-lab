#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int r, c;
    cin >> r >> c;
    vector<string> g(r);
    for (auto& s : g) cin >> s;
    vector<pair<int,int>> pt(10, {-1, -1});
    int k = 0;
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) {
            char ch = g[i][j];
            if (ch == 'S') pt[0] = {i, j};
            else if (isdigit((unsigned char)ch)) { pt[ch - '0'] = {i, j}; k = max(k, ch - '0'); }
        }
    long long total = 0;
    int dy[4] = {-1, 1, 0, 0}, dx[4] = {0, 0, -1, 1};
    vector<int> dist(r * c);
    for (int s = 0; s < k; s++) {
        fill(dist.begin(), dist.end(), -1);
        auto [sy, sx] = pt[s];
        auto [ty, tx] = pt[s + 1];
        queue<pair<int,int>> q;
        q.push({sy, sx});
        dist[sy * c + sx] = 0;
        while (!q.empty()) {
            auto [y, x] = q.front(); q.pop();
            for (int d = 0; d < 4; d++) {
                int ny = y + dy[d], nx = x + dx[d];
                if (ny < 0 || ny >= r || nx < 0 || nx >= c || g[ny][nx] == '#') continue;
                if (dist[ny * c + nx] >= 0) continue;
                dist[ny * c + nx] = dist[y * c + x] + 1;
                q.push({ny, nx});
            }
        }
        int d = dist[ty * c + tx];
        if (d < 0) { cout << -1 << '\n'; return 0; }
        total += d;
    }
    cout << total << '\n';
}
