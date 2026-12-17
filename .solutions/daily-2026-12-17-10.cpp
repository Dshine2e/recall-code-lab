#include <bits/stdc++.h>
using namespace std;
vector<int> par;
int findr(int x) {
    while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; }
    return x;
}
int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<long long> c[2];
    c[0].resize(n); c[1].resize(n);
    for (int i = 0; i < n; i++) if (scanf("%lld %lld", &c[0][i], &c[1][i]) != 2) return 0;
    vector<tuple<long long,int,int>> edges;
    for (int d = 0; d < 2; d++) {
        vector<int> ord(n);
        iota(ord.begin(), ord.end(), 0);
        sort(ord.begin(), ord.end(), [&](int a, int b) { return c[d][a] < c[d][b]; });
        for (int i = 0; i + 1 < n; i++)
            edges.emplace_back(c[d][ord[i + 1]] - c[d][ord[i]], ord[i], ord[i + 1]);
    }
    sort(edges.begin(), edges.end());
    par.resize(n);
    iota(par.begin(), par.end(), 0);
    long long total = 0, biggest = 0;
    for (auto &[w, a, b] : edges) {
        int ra = findr(a), rb = findr(b);
        if (ra != rb) { par[ra] = rb; total += w; biggest = w; }
    }
    printf("%lld\n%lld\n", total, biggest);
}
