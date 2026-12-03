#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    vector<int> a(n + 1, 0);
    for (int i = 1; i <= n - 1; i++) cin >> a[i];
    vector<int> d(k);
    for (auto &x : d) cin >> x;
    int pos = 0, used = 0, follow = 0;
    for (int i = 0; i < k; i++) {
        used++;
        pos += d[i];
        if (pos > n) pos = 2 * n - pos;
        if (pos >= 1 && pos <= n - 1 && a[pos] != 0) {
            pos += a[pos];
            follow++;
        }
        if (pos == n) break;
    }
    cout << pos << ' ' << used << ' ' << follow << '\n';
    return 0;
}
