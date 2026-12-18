#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> w(n + 1);
    for (int i = 1; i <= n; i++) cin >> w[i];
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> par(n + 1, 0), order;
    order.reserve(n);
    order.push_back(1);
    par[1] = -1;
    for (int i = 0; i < (int)order.size(); i++) {
        int v = order[i];
        for (int u : adj[v])
            if (u != par[v]) { par[u] = v; order.push_back(u); }
    }
    vector<ll> dv(n + 1), dc(n + 1);
    bool has = false;
    ll best = 0, ways = 0;
    for (int i = n - 1; i >= 0; i--) {
        int v = order[i];
        // 자식 사슬 값을 큰 순으로 보기 위해 모으기
        vector<pair<ll, ll>> kids;
        for (int u : adj[v])
            if (u != par[v]) kids.push_back({dv[u], dc[u]});
        sort(kids.begin(), kids.end(), greater<pair<ll, ll>>());
        // 아래로 내려가는 사슬
        ll ext = 0;
        if (!kids.empty()) ext = max(ext, kids[0].first);
        ll c = (ext == 0) ? 1 : 0;
        for (auto& [val, cnt] : kids) if (val == ext) c += cnt;
        dv[v] = w[v] + ext;
        dc[v] = c;
        // v 를 꼭대기로 하는 경로
        ll t = 0;
        if (kids.size() >= 1) t = max(t, kids[0].first);
        if (kids.size() >= 2) t = max(t, kids[0].first + kids[1].first);
        ll total = (t == 0) ? 1 : 0;
        for (auto& [val, cnt] : kids) if (val == t) total += cnt;
        if (kids.size() >= 2 && kids[0].first + kids[1].first == t) {
            // 합이 t 인 서로 다른 두 자식 쌍: 값을 사전으로 세어 짝 맞추기
            map<ll, ll> seen;
            for (auto& [val, cnt] : kids) {
                auto it = seen.find(t - val);
                if (it != seen.end()) total += it->second * cnt;
                seen[val] += cnt;
            }
        }
        ll value = w[v] + t;
        if (!has || value > best) { has = true; best = value; ways = total; }
        else if (value == best) ways += total;
    }
    cout << best << '\n' << ways << '\n';
}
