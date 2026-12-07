#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<long long> t(n + 1);
    for (int i = 1; i <= n; i++) cin >> t[i];
    vector<vector<int>> g(n + 1), rg(n + 1);
    vector<int> outdeg(n + 1, 0), indeg(n + 1, 0);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        g[a].push_back(b);
        rg[b].push_back(a);
        indeg[b]++;
        outdeg[a]++;
    }
    // 앞으로: 가장 이른 끝 시각
    vector<long long> ef(n + 1, 0);
    queue<int> q;
    for (int v = 1; v <= n; v++) if (indeg[v] == 0) q.push(v);
    int done = 0;
    vector<long long> es(n + 1, 0);
    while (!q.empty()) {
        int v = q.front(); q.pop();
        done++;
        ef[v] = es[v] + t[v];
        for (int w : g[v]) {
            es[w] = max(es[w], ef[v]);
            if (--indeg[w] == 0) q.push(w);
        }
    }
    if (done < n) {
        cout << -1 << ' ' << n - done << '\n';
        return 0;
    }
    long long T = 0;
    for (int v = 1; v <= n; v++) T = max(T, ef[v]);
    // 뒤로: 가장 늦은 끝 시각(역방향 그래프에서 따로 위상 정렬)
    vector<long long> lf(n + 1, T);
    for (int v = 1; v <= n; v++) if (outdeg[v] == 0) q.push(v);
    while (!q.empty()) {
        int v = q.front(); q.pop();
        long long ls = lf[v] - t[v];
        for (int u : rg[v]) {
            lf[u] = min(lf[u], ls);
            if (--outdeg[u] == 0) q.push(u);
        }
    }
    vector<int> crit;
    for (int v = 1; v <= n; v++) if (lf[v] == ef[v]) crit.push_back(v);
    string out = to_string(T) + "\n" + to_string(crit.size()) + "\n";
    for (size_t i = 0; i < crit.size(); i++) {
        out += to_string(crit[i]);
        out += (i + 1 < crit.size() ? ' ' : '\n');
    }
    cout << out;
    return 0;
}
