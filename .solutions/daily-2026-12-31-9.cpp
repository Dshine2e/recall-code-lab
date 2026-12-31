#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;

int main() {
    string a, b, c;
    cin >> a >> b >> c;
    int n = a.size(), m = b.size();
    if (n + m != (int)c.size()) {
        cout << 0 << '\n' << -1 << '\n';
        return 0;
    }
    vector<vector<long long>> cnt(n + 1, vector<long long>(m + 1, 0));
    vector<vector<char>> ok(n + 1, vector<char>(m + 1, 0));
    cnt[n][m] = 1;
    ok[n][m] = 1;
    for (int i = n; i >= 0; i--) {
        for (int j = m; j >= 0; j--) {
            if (i == n && j == m) continue;
            char ch = c[i + j];
            long long v = 0;
            char f = 0;
            if (i < n && a[i] == ch && ok[i + 1][j]) { v += cnt[i + 1][j]; f = 1; }
            if (j < m && b[j] == ch && ok[i][j + 1]) { v += cnt[i][j + 1]; f = 1; }
            cnt[i][j] = v % MOD;
            ok[i][j] = f;
        }
    }
    if (!ok[0][0]) {
        cout << 0 << '\n' << -1 << '\n';
        return 0;
    }
    string path;
    int i = 0, j = 0;
    while (i + j < n + m) {
        if (i < n && a[i] == c[i + j] && ok[i + 1][j]) { path += 'A'; i++; }
        else { path += 'B'; j++; }
    }
    cout << cnt[0][0] << '\n' << path << '\n';
    return 0;
}
