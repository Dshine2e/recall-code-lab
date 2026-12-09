#include <bits/stdc++.h>
using namespace std;

int pre[3][501][501];

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, q;
    cin >> n >> m >> q;
    const string kinds = "BCP";
    for (int i = 1; i <= n; i++) {
        string row;
        cin >> row;
        for (int j = 1; j <= m; j++) {
            for (int t = 0; t < 3; t++) {
                int v = (row[j - 1] == kinds[t]) ? 1 : 0;
                pre[t][i][j] = pre[t][i - 1][j] + pre[t][i][j - 1] - pre[t][i - 1][j - 1] + v;
            }
        }
    }
    string out;
    while (q--) {
        int r1, c1, r2, c2;
        cin >> r1 >> c1 >> r2 >> c2;
        int cnt[3];
        for (int t = 0; t < 3; t++)
            cnt[t] = pre[t][r2][c2] - pre[t][r1 - 1][c2] - pre[t][r2][c1 - 1] + pre[t][r1 - 1][c1 - 1];
        int best = max({cnt[0], cnt[1], cnt[2]});
        for (int t = 0; t < 3; t++) if (cnt[t] == best) out += kinds[t];
        out += ' ';
        out += to_string(best);
        out += '\n';
    }
    cout << out;
    return 0;
}
