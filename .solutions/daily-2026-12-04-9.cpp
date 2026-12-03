#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    scanf("%d", &n);
    vector<vector<long long>> s(n, vector<long long>(n));
    for (auto &r : s) for (auto &x : r) scanf("%lld", &x);
    int full = 1 << n;
    // 끌어오기 방식: dp[mask] = 부스 집합 mask 를 앞의 popcount(mask) 개 동아리가 쓴 상태
    vector<long long> best(full, -1), ways(full, 0);
    best[0] = 0;
    ways[0] = 1;
    for (int mask = 1; mask < full; mask++) {
        int club = __builtin_popcount(mask) - 1;  // 마지막에 배정된 동아리
        for (int j = 0; j < n; j++) {
            if (!(mask >> j & 1) || s[club][j] < 0) continue;
            int pm = mask ^ (1 << j);
            if (best[pm] < 0) continue;
            long long v = best[pm] + s[club][j];
            if (v > best[mask]) { best[mask] = v; ways[mask] = ways[pm]; }
            else if (v == best[mask]) ways[mask] += ways[pm];
        }
    }
    if (best[full - 1] < 0) printf("-1\n");
    else printf("%lld %lld\n", best[full - 1], ways[full - 1]);
    return 0;
}
