#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<vector<int>> g(n + 1);
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        cin >> a >> b;
        g[a].push_back(b);
        g[b].push_back(a);
    }
    // 부모 배열과 방문 순서를 구한 뒤, 거꾸로 올라가며 부분 트리 크기를 모은다.
    vector<int> par(n + 1, 0), order, pos(n + 1), sz(n + 1, 1);
    order.reserve(n);
    vector<int> st = {1};
    par[1] = -1;
    while (!st.empty()) {
        int v = st.back(); st.pop_back();
        pos[v] = order.size();
        order.push_back(v);
        for (int w : g[v]) if (w != par[v]) { par[w] = v; st.push_back(w); }
    }
    for (int i = n - 1; i > 0; i--) sz[par[order[i]]] += sz[order[i]];
    // 스택 전위 순서에서 v 의 부분 트리는 pos[v] .. pos[v] + sz[v] - 1 에 연속으로 놓인다.
    auto inside = [&](int a, int b) { // b 가 a 의 부분 트리 안에 있는가
        return pos[a] <= pos[b] && pos[b] < pos[a] + sz[a];
    };
    string out;
    while (q--) {
        int u, v;
        cin >> u >> v;
        if (inside(u, v)) out += "BOSS\n";
        else if (inside(v, u)) out += "SUB\n";
        else out += "NONE\n";
    }
    cout << out;
    return 0;
}
