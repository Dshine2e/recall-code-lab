#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; cin >> n;
    vector<long long> s(n), e(n);
    for (int i = 0; i < n; i++) cin >> s[i] >> e[i];
    vector<int> ord(n);
    iota(ord.begin(), ord.end(), 0);
    sort(ord.begin(), ord.end(), [&](int a, int b) { return s[a] < s[b]; });
    vector<int> g(n), sz;
    long long end = -1;
    for (int i : ord) {
        if (sz.empty() || s[i] >= end) { sz.push_back(0); end = e[i]; }
        else end = max(end, e[i]);
        sz.back()++;
        g[i] = sz.size();
    }
    int best = 0;
    for (int k = 0; k < (int)sz.size(); k++) if (sz[k] > sz[best]) best = k;
    string out = to_string(sz.size()) + "\n";
    for (int i = 0; i < n; i++) { if (i) out += ' '; out += to_string(g[i]); }
    out += "\n" + to_string(best + 1) + " " + to_string(sz[best]) + "\n";
    cout << out;
}
