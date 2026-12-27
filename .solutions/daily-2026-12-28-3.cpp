#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    map<string, int> idx;
    vector<vector<string>> g;
    for (int i = 0; i < n; i++) {
        string w;
        cin >> w;
        string key = w;
        sort(key.begin(), key.end());
        auto it = idx.find(key);
        if (it == idx.end()) {
            idx[key] = g.size();
            g.push_back({w});
        } else {
            g[it->second].push_back(w);
        }
    }
    cout << g.size() << "\n";
    vector<int> ids;
    for (int i = 0; i < (int)g.size(); i++)
        if (g[i].size() >= 2) ids.push_back(i);
    stable_sort(ids.begin(), ids.end(), [&](int a, int b) { return g[a].size() > g[b].size(); });
    if (ids.empty()) cout << "NONE\n";
    for (int i : ids) {
        cout << g[i].size();
        for (auto &w : g[i]) cout << " " << w;
        cout << "\n";
    }
    return 0;
}
