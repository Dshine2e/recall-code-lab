#include <bits/stdc++.h>
using namespace std;

int n;
vector<long long> a;

// 합이 x 이하인 짝 수: 각 i 에 대해 upper_bound 로 짝이 될 수 있는 끝을 찾는다
long long countLe(long long x) {
    long long total = 0;
    for (int i = 0; i < n; i++) {
        long long need = x - a[i];
        int j = upper_bound(a.begin() + i + 1, a.end(), need) - a.begin();
        total += j - (i + 1);
    }
    return total;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    long long k;
    cin >> n >> k;
    a.resize(n);
    for (auto &x : a) cin >> x;
    sort(a.begin(), a.end());
    long long lo = 0, hi = 2000000000LL;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (countLe(mid) >= k) hi = mid;
        else lo = mid + 1;
    }
    cout << lo << "\n" << countLe(lo) - countLe(lo - 1) << "\n";
    return 0;
}
