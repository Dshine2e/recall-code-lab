#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int m;
    cin >> m;
    vector<pair<long long, long long>> e(m);
    for (auto &p : e) cin >> p.first >> p.second;
    sort(e.begin(), e.end());
    e.erase(unique(e.begin(), e.end()), e.end());
    long long mutual = 0, oneway = 0;
    for (auto &p : e) {
        pair<long long, long long> r = {p.second, p.first};
        if (binary_search(e.begin(), e.end(), r)) mutual++;
        else oneway++;
    }
    cout << mutual / 2 << "\n" << oneway << "\n";
    return 0;
}
