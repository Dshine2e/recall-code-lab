#include <bits/stdc++.h>
using namespace std;

int main() {
    const long long MOD = 1000000007LL;
    int n, m, s, t;
    if (scanf("%d %d %d %d", &n, &m, &s, &t) != 4) return 0;
    vector<vector<int>> g(n + 1);
    for (int i = 0; i < m; i++) {
        int u, v;
        if (scanf("%d %d", &u, &v) != 2) return 0;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    // level-by-level BFS: finish a whole layer, then sum ways from the previous layer
    vector<int> d(n + 1, -1);
    vector<long long> w(n + 1, 0);
    vector<int> cur = {s};
    d[s] = 0; w[s] = 1;
    int level = 0;
    while (!cur.empty()) {
        vector<int> nxt;
        for (int x : cur)
            for (int y : g[x])
                if (d[y] == -1) { d[y] = level + 1; nxt.push_back(y); }
        for (int y : nxt) {
            long long sum = 0;
            for (int x : g[y]) if (d[x] == level) sum += w[x];
            w[y] = sum % MOD;
        }
        cur.swap(nxt);
        level++;
    }
    if (d[t] == -1) printf("-1\n");
    else printf("%d %lld\n", d[t], w[t]);
    int un = 0;
    for (int v = 1; v <= n; v++) if (d[v] == -1) un++;
    printf("%d\n", un);
    return 0;
}
