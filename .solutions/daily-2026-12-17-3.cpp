#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, j, k;
    cin >> n >> j >> k;
    vector<pair<int,int>> rows;
    for (int i = 1; i <= n; i++) {
        vector<int> s(j);
        for (auto &x : s) cin >> x;
        sort(s.begin(), s.end());
        int t = 0;
        for (int a = k; a < j - k; a++) t += s[a];
        rows.push_back({-t, i});
    }
    sort(rows.begin(), rows.end());
    for (auto &r : rows) printf("%d %d\n", r.second, -r.first);
}
