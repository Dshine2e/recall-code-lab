#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m, a, b;
    scanf("%d %d %d %d", &n, &m, &a, &b);
    vector<vector<long long>> P(n + 1, vector<long long>(m + 1, 0));
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++) {
            long long x;
            scanf("%lld", &x);
            P[i][j] = x + P[i - 1][j] + P[i][j - 1] - P[i - 1][j - 1];
        }
    long long best = LLONG_MIN, cnt = 0;
    for (int t = 0; t < 2; t++) {
        int h = t == 0 ? a : b, w = t == 0 ? b : a;
        if (t == 1 && a == b) break;
        if (h > n || w > m) continue;
        for (int i = h; i <= n; i++)
            for (int j = w; j <= m; j++) {
                long long s = P[i][j] - P[i - h][j] - P[i][j - w] + P[i - h][j - w];
                if (s > best) { best = s; cnt = 1; }
                else if (s == best) cnt++;
            }
    }
    printf("%lld %lld\n", best, cnt);
    return 0;
}
