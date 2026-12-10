#include <bits/stdc++.h>
using namespace std;
int n, k;
vector<int> a;  // 압축한 값
// 길이 L 인 창 가운데 종류가 k 이하인 창의 개수
long long countOk(int L) {
    vector<int> c(n, 0);
    int kinds = 0;
    long long ok = 0;
    for (int i = 0; i < n; i++) {
        if (c[a[i]]++ == 0) kinds++;
        if (i >= L) { if (--c[a[i - L]] == 0) kinds--; }
        if (i >= L - 1 && kinds <= k) ok++;
    }
    return ok;
}
int main() {
    if (scanf("%d %d", &n, &k) != 2) return 0;
    vector<long long> raw(n);
    for (auto &x : raw) if (scanf("%lld", &x) != 1) return 0;
    vector<long long> s = raw;
    sort(s.begin(), s.end());
    s.erase(unique(s.begin(), s.end()), s.end());
    a.resize(n);
    for (int i = 0; i < n; i++) a[i] = lower_bound(s.begin(), s.end(), raw[i]) - s.begin();
    // 길이 L 이 되면 L-1 도 된다(단조) → 가장 긴 L 을 이분 탐색
    int lo = 1, hi = n;  // 길이 1 은 항상 가능(k ≥ 1)
    while (lo < hi) {
        int mid = (lo + hi + 1) / 2;
        if (countOk(mid) > 0) lo = mid; else hi = mid - 1;
    }
    printf("%d %lld\n", lo, countOk(lo));
}
