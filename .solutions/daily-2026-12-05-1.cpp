#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> x(n);
    for (auto &v : x) cin >> v;
    sort(x.begin(), x.end());
    int best = -1, cnt = 0;
    for (int i = 1; i < n; i++) {
        int g = x[i] - x[i - 1];
        if (g > best) { best = g; cnt = 1; }
        else if (g == best) cnt++;
    }
    for (int i = 0; i < n; i++) cout << x[i] << (i + 1 < n ? ' ' : '\n');
    cout << best << ' ' << cnt << '\n';
}
