#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<vector<int>, string>> v(n);
    for (int i = 0; i < n; i++) {
        string s;
        cin >> s;
        vector<int> k;
        stringstream ss(s);
        string part;
        while (getline(ss, part, '.')) k.push_back(stoi(part));
        while (k.size() < 4) k.push_back(0);
        v[i] = {k, s};
    }
    stable_sort(v.begin(), v.end(), [](const auto& a, const auto& b) { return a.first < b.first; });
    int distinct = 0;
    for (int i = 0; i < n; i++)
        if (i == 0 || v[i].first != v[i - 1].first) distinct++;
    cout << distinct << "\n";
    for (auto& p : v) cout << p.second << "\n";
    return 0;
}
