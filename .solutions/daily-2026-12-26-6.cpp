#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> color(n + 1, -1);
    int bad = 0;
    long long total = 0;
    for (int s = 1; s <= n; s++) {
        if (color[s] >= 0) continue;
        color[s] = 0;
        int cnt[2] = {1, 0};
        bool ok = true;
        vector<int> st = {s};
        while (!st.empty()) {
            int v = st.back();
            st.pop_back();
            for (int u : adj[v]) {
                if (color[u] < 0) {
                    color[u] = color[v] ^ 1;
                    cnt[color[u]]++;
                    st.push_back(u);
                } else if (color[u] == color[v]) ok = false;
            }
        }
        if (ok) total += min(cnt[0], cnt[1]);
        else bad++;
    }
    if (bad) cout << "NO " << bad << "\n";
    else cout << "YES " << total << "\n";
}
