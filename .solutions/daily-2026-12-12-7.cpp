#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long limit;
    cin >> n >> limit;
    vector<pair<long long, long long>> ev;  // (시각, 변화량)
    ev.reserve(2 * n);
    for (int i = 0; i < n; i++) {
        long long s, e, p;
        cin >> s >> e >> p;
        ev.push_back({s, p});
        ev.push_back({e, -p});
    }
    sort(ev.begin(), ev.end());
    long long cur = 0, best = -1, bestT = 0, over = 0;
    size_t i = 0;
    while (i < ev.size()) {
        long long t = ev[i].first;
        while (i < ev.size() && ev[i].first == t) cur += ev[i++].second;
        if (i == ev.size()) break;  // 마지막 시각 뒤로는 켜진 기기가 없다
        if (cur > best) { best = cur; bestT = t; }
        if (cur > limit) over += ev[i].first - t;
    }
    cout << best << " " << bestT << "\n" << over << "\n";
    return 0;
}
