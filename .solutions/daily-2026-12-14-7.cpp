#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long m;
    cin >> n >> m;
    // 누적 나머지를 (나머지, 위치) 로 정렬해 같은 나머지 묶음별로 센다 (Python 과 다른 방식)
    vector<pair<long long, int>> v;
    v.push_back({0, 0});
    long long cur = 0;
    for (int i = 1; i <= n; i++) {
        long long a;
        cin >> a;
        cur = (cur + a) % m;
        v.push_back({cur, i});
    }
    sort(v.begin(), v.end());
    long long total = 0;
    int bl = 0, bs = 0;
    for (size_t i = 0; i < v.size();) {
        size_t j = i;
        while (j < v.size() && v[j].first == v[i].first) j++;
        long long k = j - i;
        total += k * (k - 1) / 2;
        if (k >= 2) {
            int len = v[j - 1].second - v[i].second;
            int st = v[i].second + 1;
            if (len > bl || (len == bl && st < bs)) { bl = len; bs = st; }
        }
        i = j;
    }
    if (total == 0) cout << 0 << '\n';
    else cout << total << '\n' << bl << ' ' << bs << '\n';
    return 0;
}
