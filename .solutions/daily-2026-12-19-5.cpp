#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int h, w;
    cin >> h >> w;
    vector<vector<long long>> pre(h + 1, vector<long long>(w + 1, 0));
    for (int i = 1; i <= h; i++)
        for (int j = 1; j <= w; j++) {
            long long a;
            cin >> a;
            pre[i][j] = pre[i - 1][j] + pre[i][j - 1] - pre[i - 1][j - 1] + a;
        }
    auto rect = [&](int r1, int c1, int r2, int c2) {  // 1-based, 양끝 포함
        return pre[r2][c2] - pre[r1 - 1][c2] - pre[r2][c1 - 1] + pre[r1 - 1][c1 - 1];
    };
    int q;
    cin >> q;
    string out;
    while (q--) {
        int r, c;
        long long s;
        cin >> r >> c >> s;
        int lo = 0, hi = min(h - r + 1, w - c + 1);
        while (lo < hi) {
            int k = (lo + hi + 1) / 2;
            if (rect(r, c, r + k - 1, c + k - 1) <= s) lo = k;
            else hi = k - 1;
        }
        out += to_string(lo) + '\n';
    }
    cout << out;
}
