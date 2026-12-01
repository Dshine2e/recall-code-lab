#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long t;
    cin >> n >> t;
    vector<pair<long long, long long>> iv(n);
    for (auto &x : iv) cin >> x.first >> x.second;
    sort(iv.begin(), iv.end());
    long long cur = 0;
    int cnt = 0, i = 0;
    while (cur < t) {
        long long best = cur;
        for (; i < n && iv[i].first <= cur; i++) best = max(best, iv[i].second);
        if (best <= cur) { cout << -1 << '\n'; return 0; }
        cur = best;
        cnt++;
    }
    cout << cnt << '\n';
    return 0;
}
