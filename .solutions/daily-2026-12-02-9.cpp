#include <bits/stdc++.h>
using namespace std;

int main() {
    int R, C, P;
    cin >> R >> C >> P;
    vector<string> g(R);
    for (auto& s : g) cin >> s;
    string cmd;
    cin >> cmd;
    int ry = 0, rx = 0;
    for (int i = 0; i < R; i++)
        for (int j = 0; j < C; j++)
            if (g[i][j] == 'R') { ry = i; rx = j; g[i][j] = '.'; }
    long long moved = 0, filled = 0;
    size_t pos = 0;
    while (pos < cmd.size()) {
        char d = cmd[pos++];
        int times = 0;
        bool has = false;
        while (pos < cmd.size() && isdigit((unsigned char)cmd[pos])) {
            times = times * 10 + (cmd[pos] - '0');
            pos++;
            has = true;
        }
        if (!has) times = 1;
        int dy = 0, dx = 0;
        if (d == 'U') dy = -1;
        else if (d == 'D') dy = 1;
        else if (d == 'L') dx = -1;
        else dx = 1;
        while (times--) {
            int ny = ry + dy, nx = rx + dx;
            char cell = g[ny][nx];
            if (cell == '#' || cell == 'O') continue;
            if (cell == 'B') {
                int ey = ny, ex = nx, k = 0;
                while (g[ey][ex] == 'B') { k++; ey += dy; ex += dx; }
                if (k > P || g[ey][ex] == '#') continue;
                if (g[ey][ex] == 'O') { g[ey][ex] = '.'; filled++; }
                else g[ey][ex] = 'B';
                g[ny][nx] = '.';
            }
            ry = ny; rx = nx;
            moved++;
        }
    }
    g[ry][rx] = 'R';
    for (auto& s : g) cout << s << '\n';
    cout << moved << ' ' << filled << '\n';
    return 0;
}
