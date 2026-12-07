#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int h, w;
    cin >> h >> w;
    vector<string> g(h);
    int r = 0, c = 0;
    for (int i = 0; i < h; i++) {
        cin >> g[i];
        for (int j = 0; j < w; j++)
            if (g[i][j] == 'S') { r = i; c = j; }
    }
    string cmd;
    cin >> cmd;
    const int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    int d = 0;
    long long bumps = 0, visited = 1;
    vector<vector<char>> seen(h, vector<char>(w, 0));
    seen[r][c] = 1;
    for (char ch : cmd) {
        if (ch == 'L') d = (d + 3) % 4;
        else if (ch == 'R') d = (d + 1) % 4;
        else {
            int k = (ch == 'F') ? d : (d + 2) % 4;
            int nr = r + dr[k], nc = c + dc[k];
            if (nr >= 0 && nr < h && nc >= 0 && nc < w && g[nr][nc] != '#') {
                r = nr; c = nc;
                if (!seen[r][c]) { seen[r][c] = 1; visited++; }
            } else bumps++;
        }
    }
    cout << r + 1 << ' ' << c + 1 << ' ' << "NESW"[d] << '\n';
    cout << bumps << ' ' << visited << '\n';
    return 0;
}
