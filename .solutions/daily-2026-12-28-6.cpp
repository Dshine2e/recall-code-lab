#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<pair<long long, int>> a(n);
    for (auto &p : a) cin >> p.first >> p.second;
    sort(a.begin(), a.end());
    vector<int> cnt(k + 1, 0);
    int kinds = 0;
    long long best = LLONG_MAX, bestLeft = 0;
    int l = 0;
    for (int r = 0; r < n; r++) {
        if (cnt[a[r].second]++ == 0) kinds++;
        while (kinds == k) {
            long long span = a[r].first - a[l].first;
            if (span < best) { best = span; bestLeft = a[l].first; }
            if (--cnt[a[l].second] == 0) kinds--;
            l++;
        }
    }
    cout << best << " " << bestLeft << "\n";
    return 0;
}
