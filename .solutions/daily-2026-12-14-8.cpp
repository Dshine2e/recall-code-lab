#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    // 스택으로 깊이 우선 순회 (Python 은 너비 우선)
    vector<int> par(n + 1, 0), dep(n + 1, -1);
    vector<int> st = {1};
    dep[1] = 0;
    while (!st.empty()) {
        int u = st.back();
        st.pop_back();
        for (int v : adj[u])
            if (dep[v] < 0) { dep[v] = dep[u] + 1; par[v] = u; st.push_back(v); }
    }
    vector<int> lev(n + 1, 0), sib(n + 1, 0);
    for (int v = 1; v <= n; v++) {
        lev[dep[v]]++;
        if (v != 1) sib[par[v]]++;
    }
    int q;
    cin >> q;
    string out;
    while (q--) {
        int x;
        cin >> x;
        int c = (x == 1) ? 0 : lev[dep[x]] - sib[par[x]];
        out += to_string(dep[x]) + " " + to_string(c) + "\n";
    }
    cout << out;
    return 0;
}
