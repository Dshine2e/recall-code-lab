#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long k;
    cin >> n >> k;
    unordered_set<long long> seen, dup;
    seen.reserve(n * 2 + 1);
    for (int i = 0; i < n; i++) {
        long long x;
        cin >> x;
        if (!seen.insert(x).second) dup.insert(x);
    }
    long long cnt = 0, best = LLONG_MAX;
    if (k == 0) {
        for (long long v : dup) { cnt++; best = min(best, v); }
    } else {
        for (long long v : seen)
            if (seen.count(v + k)) { cnt++; best = min(best, v); }
    }
    cout << cnt << "\n";
    if (cnt) cout << best << " " << best + k << "\n";
    else cout << -1 << "\n";
}
