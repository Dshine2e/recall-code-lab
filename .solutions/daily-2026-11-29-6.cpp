#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, k;
    if (scanf("%d %d", &n, &k) != 2) return 0;
    vector<int> a(n);
    for (auto& x : a) scanf("%d", &x);
    // for each left end, the smallest right end covering all kinds moves forward
    vector<int> cnt(k + 1, 0);
    int have = 0, r = 0, bestLen = INT_MAX, bestL = -1;
    for (int l = 0; l < n; l++) {
        while (r < n && have < k) {
            if (cnt[a[r]]++ == 0) have++;
            r++;
        }
        if (have < k) break;
        if (r - l < bestLen) { bestLen = r - l; bestL = l; }
        if (--cnt[a[l]] == 0) have--;
    }
    if (bestL < 0) puts("-1");
    else printf("%d %d\n", bestLen, bestL + 1);
}
