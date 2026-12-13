#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long s;
    cin >> n >> s;
    vector<long long> a(n);
    for (auto& v : a) cin >> v;
    int best = 0, cnt = 0, start = 0, left = 0;
    long long total = 0;
    for (int right = 0; right < n; right++) {
        total += a[right];
        if (total < s) continue;
        while (total - a[left] >= s) total -= a[left++];
        int len = right - left + 1;
        if (best == 0 || len < best) { best = len; cnt = 1; start = left + 1; }
        else if (len == best) cnt++;
    }
    if (best == 0) cout << 0 << '\n';
    else cout << best << ' ' << cnt << ' ' << start << '\n';
    return 0;
}
