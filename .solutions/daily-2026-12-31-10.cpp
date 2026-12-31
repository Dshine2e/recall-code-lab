#include <bits/stdc++.h>
using namespace std;

long long darkLen(const vector<long long> &p, long long L, long long r) {
    long long covered = 0, end = 0;
    for (long long x : p) {
        long long lo = max(x - r, end), hi = min(x + r, L);
        if (hi > lo) { covered += hi - lo; end = hi; }
    }
    return L - covered;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long L, D;
    cin >> n >> L >> D;
    vector<long long> p(n);
    for (auto &x : p) cin >> x;
    sort(p.begin(), p.end());
    long long lo = 0, hi = L;
    while (lo < hi) {
        long long mid = (lo + hi) / 2;
        if (darkLen(p, L, mid) <= D) hi = mid;
        else lo = mid + 1;
    }
    cout << lo << ' ' << darkLen(p, L, lo) << '\n';
    return 0;
}
