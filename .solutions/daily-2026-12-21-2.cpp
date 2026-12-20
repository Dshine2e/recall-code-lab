#include <bits/stdc++.h>
using namespace std;

int main() {
    int r, c;
    cin >> r >> c;
    vector<vector<int>> h(r, vector<int>(c));
    for (auto &row : h)
        for (auto &x : row) cin >> x;
    int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
    vector<array<int, 3>> res;
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) {
            bool ok = true;
            for (int d = 0; d < 4; d++) {
                int ni = i + dr[d], nj = j + dc[d];
                if (ni < 0 || nj < 0 || ni >= r || nj >= c) continue;
                if (h[ni][nj] >= h[i][j]) ok = false;
            }
            if (ok) res.push_back({i + 1, j + 1, h[i][j]});
        }
    printf("%d\n", (int)res.size());
    for (auto &p : res) printf("%d %d %d\n", p[0], p[1], p[2]);
    return 0;
}
