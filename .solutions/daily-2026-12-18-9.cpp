#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<vector<int>> rev(n + 1);
    vector<int> deg(n + 1, 0);
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        rev[v].push_back(u);
        deg[u]++;
    }
    vector<char> res(n + 1, 'D');
    queue<int> q;
    for (int v = 1; v <= n; v++)
        if (deg[v] == 0) { res[v] = 'L'; q.push(v); }
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        for (int u : rev[v]) {
            if (res[u] != 'D') continue;
            if (res[v] == 'L') {
                res[u] = 'W';
                q.push(u);
            } else if (--deg[u] == 0) {
                res[u] = 'L';
                q.push(u);
            }
        }
    }
    string s(res.begin() + 1, res.end());
    int w = 0, l = 0, d = 0;
    for (char c : s) {
        if (c == 'W') w++;
        else if (c == 'L') l++;
        else d++;
    }
    cout << s << "\n" << w << " " << l << " " << d << "\n";
    return 0;
}
