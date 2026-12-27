#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<pair<long long, int>> s(n);
    for (int i = 0; i < n; i++) { cin >> s[i].first; s[i].second = i + 1; }
    sort(s.begin(), s.end());
    vector<long long> xs(n);
    for (int i = 0; i < n; i++) xs[i] = s[i].first;
    string out;
    for (int j = 0; j < q; j++) {
        long long h;
        cin >> h;
        int i = lower_bound(xs.begin(), xs.end(), h) - xs.begin();
        long long bd = LLONG_MAX;
        int bid = -1;
        if (i > 0) { bd = h - xs[i - 1]; bid = s[i - 1].second; }
        if (i < n && xs[i] - h < bd) { bd = xs[i] - h; bid = s[i].second; }
        out += to_string(bid) + " " + to_string(bd) + "\n";
    }
    cout << out;
    return 0;
}
