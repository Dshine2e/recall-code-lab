#include <bits/stdc++.h>
using namespace std;
vector<int> par, sz, ed;
int findr(int x) {
    while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; }
    return x;
}
int main() {
    int n, m;
    if (scanf("%d %d", &n, &m) != 2) return 0;
    par.resize(n + 1); sz.assign(n + 1, 1); ed.assign(n + 1, 0);
    iota(par.begin(), par.end(), 0);
    int k = 0;
    for (int j = 0; j < m; j++) {
        int x, y;
        if (scanf("%d %d", &x, &y) != 2) return 0;
        int rx = findr(x), ry = findr(y);
        if (rx == ry) {
            if (ed[rx] + 1 > sz[rx]) break;
            ed[rx]++;
        } else {
            if (ed[rx] + ed[ry] + 1 > sz[rx] + sz[ry]) break;
            if (sz[rx] < sz[ry]) swap(rx, ry);
            par[ry] = rx; sz[rx] += sz[ry]; ed[rx] += ed[ry] + 1;
        }
        k++;
    }
    long long full = 0;
    for (int v = 1; v <= n; v++)
        if (par[v] == v && ed[v] == sz[v]) full += sz[v];
    printf("%d\n%lld\n", k, full);
}
