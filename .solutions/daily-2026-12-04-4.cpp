#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    scanf("%d", &n);
    vector<long long> w(n + 1);
    for (int i = 1; i <= n; i++) scanf("%lld", &w[i]);
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    // 큐로 너비 우선 순서를 만든 뒤 거꾸로 모으기 (Python 쪽과 다른 방식)
    vector<int> par(n + 1, -1), ord;
    ord.reserve(n);
    par[1] = 0;
    ord.push_back(1);
    for (size_t h = 0; h < ord.size(); h++) {
        int u = ord[h];
        for (int v : adj[u]) if (par[v] == -1) { par[v] = u; ord.push_back(v); }
    }
    vector<long long> sub(w);
    for (int i = n - 1; i >= 1; i--) sub[par[ord[i]]] += sub[ord[i]];
    long long total = sub[1], best = LLONG_MAX;
    int cnt = 0;
    for (int u = 2; u <= n; u++) {
        long long d = llabs(total - 2 * sub[u]);
        if (d < best) { best = d; cnt = 1; }
        else if (d == best) cnt++;
    }
    printf("%lld %d\n", best, cnt);
    return 0;
}
