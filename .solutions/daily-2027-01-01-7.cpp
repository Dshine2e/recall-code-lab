#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<long long, int>> ev;
    ev.reserve(2 * n);
    for (int i = 0; i < n; i++) {
        long long s, e;
        cin >> s >> e;
        ev.push_back({s, 1});
        ev.push_back({e, -1});
    }
    sort(ev.begin(), ev.end());
    int cur = 0, best = 0;
    long long len = 0;
    size_t i = 0;
    while (i < ev.size()) {
        long long t = ev[i].first;
        while (i < ev.size() && ev[i].first == t) cur += ev[i++].second;
        if (i < ev.size()) {
            long long seg = ev[i].first - t;
            if (cur > best) { best = cur; len = seg; }
            else if (cur == best) len += seg;
        }
    }
    cout << best << "\n" << len << "\n";
    return 0;
}
