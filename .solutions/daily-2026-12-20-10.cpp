#include <bits/stdc++.h>
using namespace std;

int n, k;
vector<long long> a;

int need(long long x) {
    int cnt = 0;
    int i = 0;
    while (i < n) {
        cnt++;
        long long mn = a[i], mx = a[i];
        int j = i + 1;
        while (j < n) {
            long long nmn = min(mn, a[j]), nmx = max(mx, a[j]);
            if (nmx - nmn > x) break;
            mn = nmn; mx = nmx; j++;
        }
        i = j;
    }
    return cnt;
}

int main() {
    if (scanf("%d %d", &n, &k) != 2) return 0;
    a.resize(n);
    for (auto &v : a) if (scanf("%lld", &v) != 1) return 0;
    long long lo = -1, hi = 2000000000LL;  // need(lo) > k (lo = -1 은 불가능 취급), need(hi) <= k
    while (hi - lo > 1) {
        long long mid = (lo + hi) / 2;
        if (need(mid) <= k) hi = mid;
        else lo = mid;
    }
    printf("%lld %d\n", hi, need(hi));
    return 0;
}
