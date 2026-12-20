#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<long long> a(n);
    for (auto &x : a)
        if (scanf("%lld", &x) != 1) return 0;
    const long long NEG = LLONG_MIN / 4;
    long long keep = a[0], drop = NEG, best = a[0];
    for (int i = 1; i < n; i++) {
        long long nd = max(drop == NEG ? NEG : drop + a[i], keep);
        keep = max(keep + a[i], a[i]);
        drop = nd;
        best = max({best, keep, drop});
    }
    printf("%lld\n", best);
    return 0;
}
