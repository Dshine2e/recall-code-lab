#include <bits/stdc++.h>
using namespace std;

int n;
vector<long long> w, suf;
long long ways = 0;
int best = INT_MAX;

void go(int i, long long diff, int used) {
    if (llabs(diff) > suf[i]) return;
    if (i == n) {
        ways++;
        best = min(best, used);
        return;
    }
    go(i + 1, diff, used);
    go(i + 1, diff + w[i], used + 1);
    go(i + 1, diff - w[i], used + 1);
}

int main() {
    long long x;
    cin >> n >> x;
    w.resize(n);
    for (auto& v : w) cin >> v;
    sort(w.rbegin(), w.rend());
    suf.assign(n + 1, 0);
    for (int i = n - 1; i >= 0; i--) suf[i] = suf[i + 1] + w[i];
    go(0, x, 0);
    cout << ways << ' ' << (ways ? best : -1) << '\n';
    return 0;
}
