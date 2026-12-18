#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int h, w, m;
    long long k;
    cin >> h >> w >> m >> k;
    vector<vector<long long>> d(h + 2, vector<long long>(w + 2, 0));
    for (int e = 0; e < m; e++) {
        int r1, c1, r2, c2;
        long long t;
        cin >> r1 >> c1 >> r2 >> c2 >> t;
        d[r1][c1] += t;
        d[r1][c2 + 1] -= t;
        d[r2 + 1][c1] -= t;
        d[r2 + 1][c2 + 1] += t;
    }
    long long empty = 0, atLeast = 0, best = -1, bestCnt = 0;
    for (int i = 1; i <= h; i++)
        for (int j = 1; j <= w; j++) {
            d[i][j] += d[i - 1][j] + d[i][j - 1] - d[i - 1][j - 1];
            long long v = d[i][j];
            if (v == 0) empty++;
            if (v >= k) atLeast++;
            if (v > best) { best = v; bestCnt = 1; }
            else if (v == best) bestCnt++;
        }
    cout << empty << '\n' << atLeast << '\n' << best << ' ' << bestCnt << '\n';
}
