#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int h, w;
    cin >> h >> w;
    vector<string> g(h);
    for (auto &s : g) cin >> s;
    string cmd;
    cin >> cmd;
    vector<vector<char>> occ(h, vector<char>(w, 0));
    deque<pair<int,int>> body;
    int r = 0, c = 0;
    for (int i = 0; i < h; i++)
        for (int j = 0; j < w; j++)
            if (g[i][j] == 'S') { r = i; c = j; }
    body.push_back({r, c});
    occ[r][c] = 1;
    long long length = 1;
    int crash = 0;
    for (int t = 0; t < (int)cmd.size(); t++) {
        int nr = r, nc = c;
        if (cmd[t] == 'U') nr--;
        else if (cmd[t] == 'D') nr++;
        else if (cmd[t] == 'L') nc--;
        else nc++;
        if (nr < 0 || nr >= h || nc < 0 || nc >= w || g[nr][nc] == '#') { crash = t + 1; break; }
        if (g[nr][nc] == '*') {
            g[nr][nc] = '.';
            length++;
        } else {
            auto [tr, tc] = body.front();
            body.pop_front();
            occ[tr][tc] = 0;
        }
        if (occ[nr][nc]) { crash = t + 1; break; }
        occ[nr][nc] = 1;
        body.push_back({nr, nc});
        r = nr; c = nc;
    }
    if (crash) cout << "CRASH " << crash << "\n"; else cout << "OK\n";
    cout << length << "\n";
}
