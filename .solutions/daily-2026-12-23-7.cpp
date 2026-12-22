#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    unordered_map<string, vector<pair<long long,int>>> rec;
    rec.reserve(n * 2);
    for (int i = 0; i < n; i++) {
        string name;
        long long t;
        int v;
        cin >> name >> t >> v;
        rec[name].push_back({t, v});
    }
    for (auto &kv : rec) sort(kv.second.begin(), kv.second.end());
    int q;
    cin >> q;
    string out;
    while (q--) {
        string name;
        long long t;
        cin >> name >> t;
        auto it = rec.find(name);
        if (it == rec.end()) { out += "NONE\n"; continue; }
        auto &v = it->second;
        auto pos = upper_bound(v.begin(), v.end(), make_pair(t, INT_MAX));
        if (pos == v.begin()) out += "NONE\n";
        else out += to_string(prev(pos)->second) + "\n";
    }
    cout << out;
}
