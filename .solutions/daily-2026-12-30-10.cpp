#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll k;
    cin >> n >> k;
    vector<ll> p(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        ll x;
        cin >> x;
        p[i] = p[i - 1] + x;
    }
    // 길이 len 이하에서 합이 K 이상인 구간이 있는지: 창 안 누적 합 최솟값을 단조 덱으로
    auto feasible = [&](int len) {
        deque<int> dq;
        for (int r = 1; r <= n; r++) {
            int add = r - 1;
            while (!dq.empty() && p[dq.back()] >= p[add]) dq.pop_back();
            dq.push_back(add);
            while (dq.front() < r - len) dq.pop_front();
            if (p[r] - p[dq.front()] >= k) return true;
        }
        return false;
    };
    if (!feasible(n)) {
        cout << -1 << "\n";
        return 0;
    }
    int lo = 1, hi = n;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (feasible(mid)) hi = mid;
        else lo = mid + 1;
    }
    int first = -1, cnt = 0;
    for (int l = 0; l + lo <= n; l++) {
        if (p[l + lo] - p[l] >= k) {
            if (first < 0) first = l + 1;
            cnt++;
        }
    }
    cout << lo << " " << first << " " << cnt << "\n";
    return 0;
}
