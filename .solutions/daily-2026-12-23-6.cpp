#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    long long x;
    cin >> n >> m >> x;
    vector<long long> a(n), b(m);
    for (auto &v : a) cin >> v;
    for (auto &v : b) cin >> v;
    sort(a.begin(), a.end());
    sort(b.begin(), b.end());
    int i = 0, j = m - 1;
    long long ans = 0;
    while (i < n && j >= 0) {
        long long s = a[i] + b[j];
        if (s < x) i++;
        else if (s > x) j--;
        else {
            long long va = a[i], vb = b[j], ca = 0, cb = 0;
            while (i < n && a[i] == va) { i++; ca++; }
            while (j >= 0 && b[j] == vb) { j--; cb++; }
            ans += ca * cb;
        }
    }
    cout << ans << "\n";
}
