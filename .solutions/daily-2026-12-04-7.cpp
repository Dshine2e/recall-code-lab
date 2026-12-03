#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m, k;
    scanf("%d %d %d", &n, &m, &k);
    vector<long long> a(n + 1);
    for (int i = 1; i <= n; i++) scanf("%lld", &a[i]);
    vector<int> L(m + 1), R(m + 1);
    vector<long long> V(m + 1);
    for (int j = 1; j <= m; j++) scanf("%d %d %lld", &L[j], &R[j], &V[j]);
    vector<long long> cntDiff(m + 2, 0);
    for (int t = 0; t < k; t++) {
        int x, y;
        scanf("%d %d", &x, &y);
        cntDiff[x]++;
        cntDiff[y + 1]--;
    }
    vector<long long> d(n + 2, 0);
    long long c = 0;
    for (int j = 1; j <= m; j++) {
        c += cntDiff[j];
        d[L[j]] += c * V[j];
        d[R[j] + 1] -= c * V[j];
    }
    long long cur = 0;
    for (int i = 1; i <= n; i++) {
        cur += d[i];
        printf("%lld%c", a[i] + cur, i == n ? '\n' : ' ');
    }
    return 0;
}
