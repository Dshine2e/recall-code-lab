#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> a(n);
    long long total = 0;
    for (auto& x : a) { cin >> x; total += x; }
    if (total % 3 != 0) { cout << "0\n-1\n"; return 0; }
    long long t = total / 3, s = 0, ways = 0, cnt = 0;
    int firstPos = -1, bi = -1, bj = -1;
    for (int j = 1; j < n; j++) {
        s += a[j - 1];
        if (s == 2 * t && cnt > 0) {
            ways += cnt;
            if (bi == -1) { bi = firstPos; bj = j; }
        }
        if (s == t) {
            cnt++;
            if (firstPos == -1) firstPos = j;
        }
    }
    cout << ways << "\n";
    if (bi == -1) cout << -1 << "\n";
    else cout << bi << " " << bj << "\n";
}
