#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> color(n + 1);
    for (int i = 1; i <= n; i++) cin >> color[i];
    // 색을 0..K-1 로 압축
    vector<int> vals(color.begin() + 1, color.end());
    sort(vals.begin(), vals.end());
    vals.erase(unique(vals.begin(), vals.end()), vals.end());
    for (int i = 1; i <= n; i++)
        color[i] = lower_bound(vals.begin(), vals.end(), color[i]) - vals.begin();
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<vector<int>> onPath(vals.size());
    vector<int> ans(n + 1, 0), parent(n + 1, 0), it(n + 1, 0);
    // 반복문으로 들어가기·나오기를 흉내 낸 깊이 우선 순회
    vector<int> st = {1};
    parent[1] = -1;
    ans[1] = 0;
    onPath[color[1]].push_back(1);
    while (!st.empty()) {
        int v = st.back();
        if (it[v] < (int)adj[v].size()) {
            int u = adj[v][it[v]++];
            if (u == parent[v]) continue;
            parent[u] = v;
            auto& lst = onPath[color[u]];
            ans[u] = lst.empty() ? 0 : lst.back();
            lst.push_back(u);
            st.push_back(u);
        } else {
            onPath[color[v]].pop_back();
            st.pop_back();
        }
    }
    int zero = 0;
    for (int i = 1; i <= n; i++) {
        cout << ans[i] << (i == n ? '\n' : ' ');
        if (ans[i] == 0) zero++;
    }
    cout << zero << '\n';
}
