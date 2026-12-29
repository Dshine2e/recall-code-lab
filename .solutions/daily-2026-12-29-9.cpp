#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, T;
    long long X;
    cin >> n >> m >> T >> X;
    vector<vector<pair<int, long long>>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        long long c;
        cin >> a >> b >> c;
        adj[a].push_back({b, c});
    }
    vector<char> reach(n + 1, 0);
    vector<int> st = {T};
    reach[T] = 1;
    while (!st.empty()) {
        int v = st.back(); st.pop_back();
        for (auto [w, c] : adj[v]) if (!reach[w]) { reach[w] = 1; st.push_back(w); }
    }
    vector<int> indeg(n + 1, 0);
    int cntReach = 0;
    for (int v = 1; v <= n; v++) {
        if (!reach[v]) continue;
        cntReach++;
        for (auto [w, c] : adj[v]) indeg[w]++;
    }
    vector<long long> need(n + 1, 0);
    need[T] = X % MOD;
    queue<int> q;
    if (indeg[T] == 0) q.push(T);  // 목표가 고리 안에 있으면 시작할 수 없음
    int done = 0;
    while (!q.empty()) {
        int v = q.front(); q.pop();
        done++;
        for (auto [w, c] : adj[v]) {
            need[w] = (need[w] + need[v] * (c % MOD)) % MOD;
            if (--indeg[w] == 0) q.push(w);
        }
    }
    if (done < cntReach) { cout << -1 << "\n"; return 0; }
    vector<int> raw;
    for (int v = 1; v <= n; v++) if (reach[v] && adj[v].empty()) raw.push_back(v);
    string out = to_string(raw.size()) + "\n";
    for (int v : raw) out += to_string(v) + " " + to_string(need[v]) + "\n";
    cout << out;
    return 0;
}
