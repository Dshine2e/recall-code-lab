#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    scanf("%d %d", &n, &m);
    const long long INF = LLONG_MAX / 4;
    vector<vector<long long>> d(n, vector<long long>(n, INF));
    for (int i = 0; i < n; i++) d[i][i] = 0;
    for (int e = 0; e < m; e++) {
        int a, b;
        long long w;
        scanf("%d %d %lld", &a, &b, &w);
        a--; b--;
        if (w < d[a][b]) d[a][b] = d[b][a] = w;
    }
    for (int k = 0; k < n; k++)
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (d[i][k] + d[k][j] < d[i][j]) d[i][j] = d[i][k] + d[k][j];
    int q;
    scanf("%d", &q);
    while (q--) {
        int u, v;
        long long w;
        scanf("%d %d %lld", &u, &v, &w);
        u--; v--;
        if (w < d[u][v]) {
            vector<long long> du = d[u], dv = d[v];
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++) {
                    long long c = min(du[i] + w + dv[j], dv[i] + w + du[j]);
                    if (c < d[i][j]) d[i][j] = c;
                }
        }
        long long total = 0;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++) total += d[i][j];
        printf("%lld\n", total);
    }
    return 0;
}
