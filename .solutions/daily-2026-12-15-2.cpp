#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    vector<string> g(n);
    for (auto& s : g) cin >> s;
    int total = 0, fr = -1, fc = -1, bestRow = -1, bestCnt = 0;
    for (int r = 0; r < n; r++) {
        int cnt = 0, run = 0;
        for (int c = 0; c < m; c++) {
            run = (g[r][c] == '.') ? run + 1 : 0;
            if (run >= k) {
                cnt++;
                if (fr == -1) { fr = r + 1; fc = c - k + 2; }
            }
        }
        total += cnt;
        if (cnt > bestCnt) { bestCnt = cnt; bestRow = r + 1; }
    }
    cout << total << '\n';
    if (fr == -1) cout << -1 << '\n' << -1 << '\n';
    else cout << fr << ' ' << fc << '\n' << bestRow << ' ' << bestCnt << '\n';
    return 0;
}
