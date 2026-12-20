#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;

int main() {
    int r, c, k;
    cin >> r >> c >> k;
    vector<string> g(r);
    for (auto &s : g) cin >> s;
    // cnt[i][j][m], best[i][j][m] : (i, j) 까지 합 % k == m 인 경로 수와 최대 합 (-1 = 없음)
    vector<vector<vector<long long>>> cnt(r, vector<vector<long long>>(c, vector<long long>(k, 0)));
    vector<vector<vector<int>>> best(r, vector<vector<int>>(c, vector<int>(k, -1)));
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) {
            if (g[i][j] == '#') continue;
            int v = g[i][j] - '0';
            auto &C = cnt[i][j];
            auto &B = best[i][j];
            if (i == 0 && j == 0) {
                C[v % k] = 1;
                B[v % k] = v;
                continue;
            }
            for (int t = 0; t < 2; t++) {
                int pi = t == 0 ? i - 1 : i, pj = t == 0 ? j : j - 1;
                if (pi < 0 || pj < 0 || g[pi][pj] == '#') continue;
                for (int m = 0; m < k; m++) {
                    int nm = (m + v) % k;
                    C[nm] = (C[nm] + cnt[pi][pj][m]) % MOD;
                    if (best[pi][pj][m] >= 0) B[nm] = max(B[nm], best[pi][pj][m] + v);
                }
            }
        }
    if (g[r - 1][c - 1] == '#') {
        printf("0\n-1\n");
    } else {
        printf("%lld\n%d\n", cnt[r - 1][c - 1][0], best[r - 1][c - 1][0]);
    }
    return 0;
}
