#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> a(n);
    int m = 0;
    for (auto &x : a) { cin >> x; m = max(m, x); }
    vector<int> cnt(m + 1, 0);
    for (int x : a) cnt[x]++;
    for (int d = m; d >= 1; d--) {
        long long c = 0;
        for (int k = d; k <= m; k += d) c += cnt[k];
        if (c >= 2) {
            cout << d << "\n" << c * (c - 1) / 2 << "\n";
            return 0;
        }
    }
}
