#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> g(n);
    for (auto &s : g) cin >> s;
    vector<vector<char>> vis(n, vector<char>(m, 0));
    int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};
    long long cnt = 0, bestA = 0, bestP = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) {
            if (g[i][j] != '#' || vis[i][j]) continue;
            cnt++;
            long long area = 0, per = 0;
            vector<pair<int, int>> st;
            st.push_back({i, j});
            vis[i][j] = 1;
            while (!st.empty()) {
                auto [r, c] = st.back();
                st.pop_back();
                area++;
                for (int k = 0; k < 4; k++) {
                    int nr = r + dr[k], nc = c + dc[k];
                    if (nr < 0 || nr >= n || nc < 0 || nc >= m || g[nr][nc] != '#') { per++; continue; }
                    if (!vis[nr][nc]) { vis[nr][nc] = 1; st.push_back({nr, nc}); }
                }
            }
            if (area > bestA || (area == bestA && per > bestP)) { bestA = area; bestP = per; }
        }
    cout << cnt << ' ' << bestA << ' ' << bestP << '\n';
    return 0;
}
