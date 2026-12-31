#include <bits/stdc++.h>
using namespace std;

int n, m, k;
vector<int> fixedc, color, firstSol;
vector<vector<int>> adj;
long long cnt = 0;

void go(int v) {
    if (v > n) {
        cnt++;
        if (firstSol.empty()) firstSol.assign(color.begin() + 1, color.end());
        return;
    }
    int lo = fixedc[v] ? fixedc[v] : 1, hi = fixedc[v] ? fixedc[v] : k;
    for (int c = lo; c <= hi; c++) {
        bool ok = true;
        for (int w : adj[v])
            if (w < v && color[w] == c) { ok = false; break; }
        if (!ok) continue;
        color[v] = c;
        go(v + 1);
        color[v] = 0;
    }
}

int main() {
    cin >> n >> m >> k;
    fixedc.assign(n + 1, 0);
    color.assign(n + 1, 0);
    adj.assign(n + 1, {});
    for (int i = 1; i <= n; i++) cin >> fixedc[i];
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    go(1);
    cout << cnt << '\n';
    if (firstSol.empty()) cout << -1 << '\n';
    else {
        for (int i = 0; i < n; i++) cout << firstSol[i] << (i + 1 < n ? ' ' : '\n');
    }
    return 0;
}
