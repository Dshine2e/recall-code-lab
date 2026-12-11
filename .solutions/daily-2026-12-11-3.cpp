#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<string, int>> v(n);
    for (auto &p : v) cin >> p.first >> p.second;
    stable_sort(v.begin(), v.end(), [](const pair<string, int> &a, const pair<string, int> &b) {
        return a.second > b.second;
    });
    int rank = 0;
    for (int k = 0; k < n; k++) {
        if (k == 0 || v[k].second != v[k - 1].second) rank = k + 1;
        cout << rank << ' ' << v[k].first << ' ' << v[k].second << '\n';
    }
    return 0;
}
