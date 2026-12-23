#include <bits/stdc++.h>
using namespace std;
int n, m;
vector<vector<long long>> S;
long long rect(int r1, int c1, int r2, int c2) {
    return S[r2][c2] - S[r1 - 1][c2] - S[r2][c1 - 1] + S[r1 - 1][c1 - 1];
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m;
    S.assign(n + 1, vector<long long>(m + 1, 0));
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++) {
            long long v;
            cin >> v;
            S[i][j] = v + S[i - 1][j] + S[i][j - 1] - S[i - 1][j - 1];
        }
    int q;
    cin >> q;
    string out;
    while (q--) {
        int r1, c1, r2, c2;
        cin >> r1 >> c1 >> r2 >> c2;
        long long t = rect(r1, c1, r2, c2);
        if (r2 - r1 >= 2 && c2 - c1 >= 2) t -= rect(r1 + 1, c1 + 1, r2 - 1, c2 - 1);
        out += to_string(t);
        out += '\n';
    }
    cout << out;
}
