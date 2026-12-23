#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<vector<int>> ch(n + 1);
    for (int i = 2; i <= n; i++) {
        int p;
        cin >> p;
        ch[p].push_back(i);
    }
    vector<int> tin(n + 1), tout(n + 1), dep(n + 1, 0), it(n + 1, 0);
    int timer = 0;
    vector<int> st = {1};
    tin[1] = timer++;
    while (!st.empty()) {
        int v = st.back();
        if (it[v] < (int)ch[v].size()) {
            int c = ch[v][it[v]++];
            tin[c] = timer++;
            dep[c] = dep[v] + 1;
            st.push_back(c);
        } else {
            tout[v] = timer++;
            st.pop_back();
        }
    }
    auto anc = [&](int a, int b) { return tin[a] < tin[b] && tout[b] < tout[a]; };
    int q;
    cin >> q;
    string out;
    while (q--) {
        int u, v;
        cin >> u >> v;
        if (u == v) out += "SAME\n";
        else if (anc(u, v)) out += "BOSS " + to_string(dep[v] - dep[u]) + "\n";
        else if (anc(v, u)) out += "STAFF " + to_string(dep[u] - dep[v]) + "\n";
        else out += "NONE\n";
    }
    cout << out;
}
