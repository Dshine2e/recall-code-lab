#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, q;
    if (scanf("%d %d", &n, &q) != 2) return 0;
    vector<array<int,3>> ev;
    ev.reserve(2 * n + q);
    for (int i = 0; i < n; i++) {
        int s, e;
        if (scanf("%d %d", &s, &e) != 2) return 0;
        ev.push_back({s, 1, 0});
        ev.push_back({e, 0, 0});
    }
    for (int j = 0; j < q; j++) {
        int t;
        if (scanf("%d", &t) != 1) return 0;
        ev.push_back({t, 2, j});
    }
    sort(ev.begin(), ev.end());
    vector<int> ans(q);
    int cur = 0;
    for (auto &x : ev) {
        if (x[1] == 0) cur--;
        else if (x[1] == 1) cur++;
        else ans[x[2]] = cur;
    }
    string out;
    for (int v : ans) { out += to_string(v); out += '\n'; }
    fputs(out.c_str(), stdout);
}
