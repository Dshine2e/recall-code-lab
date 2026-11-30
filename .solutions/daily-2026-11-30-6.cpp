#include <bits/stdc++.h>
using namespace std;
int n, m;
vector<vector<int>> adj;
vector<long long> cost;
vector<int> comp;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m;
    cost.assign(n + 1, 0);
    for (int i = 1; i <= n; i++) cin >> cost[i];
    adj.assign(n + 1, {});
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    comp.assign(n + 1, -1);
    vector<int> best;  // 요소 번호 -> 대표
    for (int s = 1; s <= n; s++) {
        if (comp[s] != -1) continue;
        int id = best.size();
        best.push_back(s);
        vector<int> st = {s};
        comp[s] = id;
        while (!st.empty()) {
            int v = st.back(); st.pop_back();
            for (int w : adj[v]) if (comp[w] == -1) { comp[w] = id; st.push_back(w); }
        }
    }
    // 정점을 번호 순으로 훑으며 요소별 최소 비용(동률이면 작은 번호) 갱신
    for (int v = 1; v <= n; v++) {
        int id = comp[v];
        if (cost[v] < cost[best[id]]) best[id] = v;
    }
    long long total = 0;
    for (int b : best) total += cost[b];
    sort(best.begin(), best.end());
    cout << best.size() << ' ' << total << '\n';
    for (size_t i = 0; i < best.size(); i++) cout << best[i] << (i + 1 == best.size() ? '\n' : ' ');
}
