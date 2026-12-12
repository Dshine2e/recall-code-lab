#include <bits/stdc++.h>
using namespace std;

const int LOG = 17;  // 2^17 > 100000
int n;
vector<vector<int>> adj;
vector<int> dep;
int up[LOG][100001];

int lca(int a, int b) {
    if (dep[a] < dep[b]) swap(a, b);
    int diff = dep[a] - dep[b];
    for (int k = 0; k < LOG; k++)
        if (diff >> k & 1) a = up[k][a];
    if (a == b) return a;
    for (int k = LOG - 1; k >= 0; k--)
        if (up[k][a] != up[k][b]) { a = up[k][a]; b = up[k][b]; }
    return up[0][a];
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    adj.assign(n + 1, {});
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    dep.assign(n + 1, -1);
    // 재귀 대신 BFS 로 부모와 깊이 (깊이 10^5 인 일자 트리에서도 안전)
    queue<int> bq;
    bq.push(1);
    dep[1] = 0;
    up[0][1] = 1;
    while (!bq.empty()) {
        int v = bq.front(); bq.pop();
        for (int w : adj[v]) if (dep[w] < 0) {
            dep[w] = dep[v] + 1;
            up[0][w] = v;
            bq.push(w);
        }
    }
    for (int k = 1; k < LOG; k++)
        for (int v = 1; v <= n; v++) up[k][v] = up[k - 1][up[k - 1][v]];
    int q;
    cin >> q;
    string out;
    while (q--) {
        int a, b, c, d;
        cin >> a >> b >> c >> d;
        int top = max(dep[lca(a, b)], dep[lca(c, d)]);
        int cand[4] = {lca(a, c), lca(a, d), lca(b, c), lca(b, d)};
        sort(cand, cand + 4, [](int x, int y) { return dep[x] > dep[y]; });
        int u = cand[0], v = cand[1];
        int ans;
        if (dep[u] < top) ans = 0;  // 가장 깊은 후보도 두 경로의 꼭대기보다 위면 겹치지 않음
        else {
            if (dep[v] < top) v = u;
            ans = dep[u] + dep[v] - 2 * dep[lca(u, v)] + 1;
        }
        out += to_string(ans);
        out += '\n';
    }
    cout << out;
    return 0;
}
