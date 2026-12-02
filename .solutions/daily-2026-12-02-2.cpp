#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<string> g(n);
    for (auto& r : g) cin >> r;
    bool ok[4] = {true, true, true, true};
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) {
            if (g[i][j] != g[i][n - 1 - j]) ok[0] = false;
            if (g[i][j] != g[n - 1 - i][j]) ok[1] = false;
            if (g[i][j] != g[j][i]) ok[2] = false;
            if (g[i][j] != g[n - 1 - i][n - 1 - j]) ok[3] = false;
        }
    for (int k = 0; k < 4; k++) cout << (ok[k] ? "YES" : "NO") << '\n';
    return 0;
}
