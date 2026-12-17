#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    long long d;
    cin >> n >> m >> d;
    vector<pair<long long, long long>> a(n), b(m);
    for (auto& p : a) cin >> p.first >> p.second;
    for (auto& p : b) cin >> p.first >> p.second;
    int i = 0, j = 0;
    long long total = 0, cnt = 0, first = -1;
    while (i < n && j < m) {
        long long lo = max(a[i].first, b[j].first);
        long long hi = min(a[i].second, b[j].second);
        if (lo < hi) {
            total += hi - lo;
            if (hi - lo >= d) {
                cnt++;
                if (first == -1) first = lo;
            }
        }
        if (a[i].second < b[j].second) i++;
        else j++;
    }
    cout << total << "\n" << cnt << "\n" << first << "\n";
    return 0;
}
