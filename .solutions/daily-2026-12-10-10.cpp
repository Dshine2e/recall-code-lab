#include <bits/stdc++.h>
using namespace std;
const unsigned long long MOD = 1000000007ULL;
int main() {
    int n, m, k;
    cin >> n >> m >> k;
    vector<string> g(n);
    for (auto &r : g) cin >> r;
    if (n == 1 && m == 1) { cout << 1 << '\n'; return 0; }
    // H[i][j]: 마지막 이동이 가로(오른쪽)인 도착 경로 수, V[i][j]: 마지막 이동이 세로(아래)
    vector<vector<unsigned long long>> H(n, vector<unsigned long long>(m, 0)), V = H;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (g[i][j] == '#') continue;
            if (i == 0 && j == 0) continue;
            unsigned long long h = 0, v = 0;
            // 왼쪽으로 t 칸 떨어진 곳에서 세로로 도착했거나 출발점이었던 경우
            for (int t = 1; t <= k && j - t >= 0; t++) {
                if (g[i][j - t] == '#') break;
                if (i == 0 && j - t == 0) h += 1;
                else h += V[i][j - t];
            }
            for (int t = 1; t <= k && i - t >= 0; t++) {
                if (g[i - t][j] == '#') break;
                if (i - t == 0 && j == 0) v += 1;
                else v += H[i - t][j];
            }
            H[i][j] = h % MOD;
            V[i][j] = v % MOD;
        }
    }
    cout << (H[n - 1][m - 1] + V[n - 1][m - 1]) % MOD << '\n';
}
