#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> p(n);
    for (auto &x : p) cin >> x;
    long long mx = 0, ans = 0;
    for (int i = n - 1; i >= 0; i--) {
        mx = max(mx, p[i]);
        ans += mx - p[i];
    }
    cout << ans << '\n';
    return 0;
}
