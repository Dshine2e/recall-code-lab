#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    // 열을 두 번 이어 붙인 2m 폭의 누적 표로 감싸는 구간을 한 직사각형으로 처리 (Python 과 다른 방식)
    vector<vector<long long>> p(n + 1, vector<long long>(2 * m + 1, 0));
    vector<vector<long long>> a(n + 1, vector<long long>(m + 1));
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++) cin >> a[i][j];
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= 2 * m; j++)
            p[i][j] = a[i][(j - 1) % m + 1] + p[i - 1][j] + p[i][j - 1] - p[i - 1][j - 1];
    int q;
    cin >> q;
    string out;
    while (q--) {
        int r1, r2, c1, c2;
        cin >> r1 >> r2 >> c1 >> c2;
        if (c2 < c1) c2 += m;
        long long s = p[r2][c2] - p[r1 - 1][c2] - p[r2][c1 - 1] + p[r1 - 1][c1 - 1];
        out += to_string(s);
        out += '\n';
    }
    cout << out;
    return 0;
}
