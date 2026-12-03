#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, L;
    scanf("%d %d", &n, &L);
    vector<long long> a(n);
    for (auto &x : a) scanf("%lld", &x);
    // 다른 방식: 길이 정확히 L 인 창 + 그 앞에 붙일 수 있는 가장 좋은 꼬리(카데인)
    long long win = 0;
    for (int i = 0; i < L; i++) win += a[i];
    long long best = win, tail = 0;  // tail: 창 바로 앞에서 끝나는 구간 합의 최댓값(빈 구간 허용)
    for (int r = L; r < n; r++) {
        tail = max(0LL, tail + a[r - L]);
        win += a[r] - a[r - L];
        best = max(best, win + tail);
    }
    printf("%lld\n", best);
    return 0;
}
