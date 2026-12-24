#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    ll t;
    cin >> n >> k >> t;
    vector<ll> a(n);
    for (auto& x : a) cin >> x;
    // 두 바퀴로 늘린 배열의 누적 합
    vector<ll> pre(2 * n + 1, 0);
    for (int i = 0; i < 2 * n; i++) pre[i + 1] = pre[i] + a[i % n];
    ll best = LLONG_MIN;
    int bestStart = 0, good = 0;
    for (int s = 0; s < n; s++) {
        ll sum = pre[s + k] - pre[s];
        if (sum > best) { best = sum; bestStart = s + 1; }
        if (sum >= t) good++;
    }
    cout << best << " " << bestStart << "\n" << good << "\n";
    return 0;
}
