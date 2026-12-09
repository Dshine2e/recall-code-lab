#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    vector<int> pr(n * n + 1), pc(n * n + 1);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
            int v; cin >> v;
            pr[v] = i; pc[v] = j;
        }
    vector<int> rowCnt(n, 0), colCnt(n, 0);
    int d1 = 0, d2 = 0, lines = 0;
    for (int t = 1; t <= n * n; t++) {
        int x; cin >> x;
        int r = pr[x], c = pc[x];
        if (++rowCnt[r] == n) lines++;
        if (++colCnt[c] == n) lines++;
        if (r == c && ++d1 == n) lines++;
        if (r + c == n - 1 && ++d2 == n) lines++;
        if (lines >= k) {
            cout << t << "\n" << lines << "\n";
            return 0;
        }
    }
    return 0;
}
