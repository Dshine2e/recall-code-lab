#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    vector<long long> p(n);
    for (auto &x : p) if (scanf("%lld", &x) != 1) return 0;
    sort(p.begin(), p.end());
    vector<long long> s(n + 1, 0);
    for (int i = 0; i < n; i++) s[i + 1] = s[i] + p[i];
    while (q--) {
        long long b;
        if (scanf("%lld", &b) != 1) return 0;
        // largest k with s[k] <= b, manual binary search
        int lo = 0, hi = n;
        while (lo < hi) {
            int mid = (lo + hi + 1) / 2;
            if (s[mid] <= b) lo = mid; else hi = mid - 1;
        }
        printf("%d %lld\n", lo, s[lo]);
    }
    return 0;
}
