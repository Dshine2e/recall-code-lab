#include <bits/stdc++.h>
using namespace std;

struct Err { int cnt; string first, last; };

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string line;
    getline(cin, line);
    int n = stoi(line);
    long long info = 0, warn = 0, error = 0;
    unordered_map<string, Err> err;
    for (int i = 0; i < n; i++) {
        getline(cin, line);
        if (!line.empty() && line.back() == '\r') line.pop_back();
        string t = line.substr(1, 8);
        size_t sp = line.find(' ', 11);
        string level = line.substr(11, sp - 11);
        size_t colon = line.find(':', sp + 1);
        string module = line.substr(sp + 1, colon - sp - 1);
        if (level == "INFO") info++;
        else if (level == "WARN") warn++;
        else {
            error++;
            auto it = err.find(module);
            if (it == err.end()) err[module] = {1, t, t};
            else { it->second.cnt++; it->second.last = t; }
        }
    }
    cout << "INFO " << info << " WARN " << warn << " ERROR " << error << '\n';
    vector<pair<string, Err>> v(err.begin(), err.end());
    sort(v.begin(), v.end(), [](const auto& a, const auto& b) {
        if (a.second.cnt != b.second.cnt) return a.second.cnt > b.second.cnt;
        return a.first < b.first;
    });
    if (v.empty()) cout << "NO ERROR\n";
    for (auto& [m, e] : v) cout << m << ' ' << e.cnt << ' ' << e.first << ' ' << e.last << '\n';
    return 0;
}
