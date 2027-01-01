#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    scanf("%d", &n);
    vector<pair<long long, int>> v(n);
    for (int i = 0; i < n; i++) {
        scanf("%lld", &v[i].first);
        v[i].second = i;
    }
    sort(v.begin(), v.end());
    int best = INT_MAX, groups = 0;
    long long bestVal = 0;
    for (int i = 0; i < n;) {
        int j = i;
        while (j + 1 < n && v[j + 1].first == v[i].first) j++;
        if (j > i) groups++;
        for (int k = i; k < j; k++) {
            int d = v[k + 1].second - v[k].second;
            if (d < best) { best = d; bestVal = v[i].first; }
        }
        i = j + 1;
    }
    if (best == INT_MAX) printf("-1\n");
    else printf("%d %lld\n", best, bestVal);
    printf("%d\n", groups);
    return 0;
}
