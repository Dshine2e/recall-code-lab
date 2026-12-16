#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int r, c;
    cin >> r >> c;
    vector<string> g(r);
    for (auto& row : g) cin >> row;
    vector<vector<int>> comp(r, vector<int>(c, -1));
    vector<int> sz;
    int dy[4] = {-1, 1, 0, 0}, dx[4] = {0, 0, -1, 1};
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) {
            if (g[i][j] != '#' || comp[i][j] >= 0) continue;
            int id = sz.size(), cnt = 0;
            vector<pair<int, int>> st = {{i, j}};
            comp[i][j] = id;
            while (!st.empty()) {
                auto [y, x] = st.back(); st.pop_back();
                cnt++;
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny < 0 || ny >= r || nx < 0 || nx >= c) continue;
                    if (g[ny][nx] == '#' && comp[ny][nx] < 0) {
                        comp[ny][nx] = id;
                        st.push_back({ny, nx});
                    }
                }
            }
            sz.push_back(cnt);
        }
    int orig = 0;
    for (int s : sz) orig = max(orig, s);
    long long best = 0, ways = 0;
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) {
            if (g[i][j] == '#') continue;
            int ids[4], m = 0;
            long long s = 1;
            for (int k = 0; k < 4; k++) {
                int ny = i + dy[k], nx = j + dx[k];
                if (ny < 0 || ny >= r || nx < 0 || nx >= c || comp[ny][nx] < 0) continue;
                int id = comp[ny][nx];
                bool dup = false;
                for (int t = 0; t < m; t++) if (ids[t] == id) dup = true;
                if (!dup) { ids[m++] = id; s += sz[id]; }
            }
            if (s > best) { best = s; ways = 1; }
            else if (s == best) ways++;
        }
    if (ways == 0) best = orig;
    cout << orig << '\n' << best << ' ' << ways << '\n';
    return 0;
}
