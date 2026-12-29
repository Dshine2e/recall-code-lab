#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<ll, ll> Val;  // (시너지 합, -짝 수): 클수록 좋음

Val add(Val a, Val b) { return {a.first + b.first, a.second + b.second}; }
Val sub(Val a, Val b) { return {a.first - b.first, a.second - b.second}; }

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<pair<int, ll>>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int u, v;
        ll w;
        cin >> u >> v >> w;
        adj[u].push_back({v, w});
        adj[v].push_back({u, w});
    }
    vector<int> par(n + 1, 0), order;
    vector<ll> pw(n + 1, 0);
    order.reserve(n);
    // BFS 순서로 정점을 늘어놓고 거꾸로 처리
    queue<int> q;
    q.push(1);
    par[1] = -1;
    while (!q.empty()) {
        int v = q.front(); q.pop();
        order.push_back(v);
        for (auto [to, w] : adj[v]) {
            if (to == par[v]) continue;
            par[to] = v;
            pw[to] = w;
            q.push(to);
        }
    }
    vector<Val> dp0(n + 1, {0, 0}), dp1(n + 1, {LLONG_MIN / 4, 0});
    for (int k = n - 1; k >= 0; k--) {
        int v = order[k];
        // dp0[v] 는 자식들 best 의 합으로 이미 모였다. dp1[v] 는 아직 "얻는 양의 최댓값" 이 들어 있다
        Val bestV = dp0[v];
        Val match = {LLONG_MIN / 4, 0};
        if (dp1[v].first > LLONG_MIN / 8) match = add(dp0[v], dp1[v]);
        dp1[v] = match;
        if (match > bestV) bestV = match;
        int p = par[v];
        if (p > 0) {
            dp0[p] = add(dp0[p], bestV);
            Val g = sub(add(dp0[v], Val{pw[v], -1}), bestV);
            if (dp1[p].first <= LLONG_MIN / 8 || g > dp1[p]) dp1[p] = g;
        }
        dp0[v] = bestV;  // 이제 dp0[v] 자리에 best 를 남긴다(뿌리 출력용)
    }
    cout << dp0[1].first << "\n" << -dp0[1].second << "\n";
    return 0;
}
