#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    int n;
    cin >> n;
    vector<ll> a(n);
    for (auto &x : a) cin >> x;
    int h = n / 2, r = n - h;
    vector<vector<ll>> L(h + 1), R(r + 1);
    for (int mask = 0; mask < (1 << h); mask++) {
        ll d = 0;
        for (int i = 0; i < h; i++) d += (mask >> i & 1) ? a[i] : -a[i];
        L[__builtin_popcount(mask)].push_back(d);
    }
    for (int mask = 0; mask < (1 << r); mask++) {
        ll d = 0;
        for (int i = 0; i < r; i++) d += (mask >> i & 1) ? a[h + i] : -a[h + i];
        R[__builtin_popcount(mask)].push_back(d);
    }
    ll best = LLONG_MAX;
    for (int k = 0; k <= h; k++) {
        int need = h - k;
        if (need > r) continue;
        auto &x = L[k];
        auto &y = R[need];
        sort(x.begin(), x.end());
        sort(y.begin(), y.end());
        // x 는 오름차순, -x 는 내림차순이므로 y 쪽 포인터를 뒤에서 앞으로 옮긴다
        int j = (int)y.size() - 1;
        for (ll d : x) {
            while (j > 0 && d + y[j - 1] >= 0) j--;
            best = min(best, llabs(d + y[j]));
            if (j > 0) best = min(best, llabs(d + y[j - 1]));
            if (j + 1 < (int)y.size()) best = min(best, llabs(d + y[j + 1]));
        }
    }
    cout << best << '\n';
    return 0;
}
