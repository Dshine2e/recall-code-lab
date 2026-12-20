#include <bits/stdc++.h>
using namespace std;

int main() {
    int r, c;
    cin >> r >> c;
    vector<string> g(r);
    for (auto &s : g) cin >> s;
    vector<vector<char>> seen(r, vector<char>(c, 0));
    map<vector<pair<int, int>>, int> shapes;
    int pieces = 0, best = 0;
    int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
    for (int si = 0; si < r; si++)
        for (int sj = 0; sj < c; sj++) {
            if (g[si][sj] != '#' || seen[si][sj]) continue;
            pieces++;
            vector<pair<int, int>> cells, st = {{si, sj}};
            seen[si][sj] = 1;
            while (!st.empty()) {
                auto [i, j] = st.back();
                st.pop_back();
                cells.push_back({i, j});
                for (int d = 0; d < 4; d++) {
                    int ni = i + dr[d], nj = j + dc[d];
                    if (ni < 0 || nj < 0 || ni >= r || nj >= c) continue;
                    if (seen[ni][nj] || g[ni][nj] != '#') continue;
                    seen[ni][nj] = 1;
                    st.push_back({ni, nj});
                }
            }
            int top = INT_MAX, left = INT_MAX;
            for (auto &p : cells) top = min(top, p.first), left = min(left, p.second);
            for (auto &p : cells) p.first -= top, p.second -= left;
            sort(cells.begin(), cells.end());
            best = max(best, ++shapes[cells]);
        }
    printf("%d %d %d\n", pieces, (int)shapes.size(), best);
    return 0;
}
