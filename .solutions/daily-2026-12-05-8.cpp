#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> L(n), R(n), xs;
    xs.reserve(2 * n);
    for (int i = 0; i < n; i++) {
        cin >> L[i] >> R[i];
        R[i]++;
        xs.push_back(L[i]);
        xs.push_back(R[i]);
    }
    sort(xs.begin(), xs.end());
    xs.erase(unique(xs.begin(), xs.end()), xs.end());
    auto idx = [&](long long v) { return int(lower_bound(xs.begin(), xs.end(), v) - xs.begin()); };
    vector<int> d(xs.size() + 1, 0);
    for (int i = 0; i < n; i++) {
        d[idx(L[i])]++;
        d[idx(R[i])]--;
    }
    long long ans = 0;
    int cover = 0;
    for (size_t i = 0; i + 1 < xs.size(); i++) {
        cover += d[i];
        if (cover == k) ans += xs[i + 1] - xs[i];
    }
    cout << ans << '\n';
}
