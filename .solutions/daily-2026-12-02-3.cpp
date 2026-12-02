#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (auto& x : a) cin >> x;
    int hi = a[0], lo = a[0];
    vector<int> highs, lows;
    for (int i = 1; i < n; i++) {
        if (a[i] > hi) { hi = a[i]; highs.push_back(i + 1); }
        if (a[i] < lo) { lo = a[i]; lows.push_back(i + 1); }
    }
    cout << highs.size();
    for (int d : highs) cout << ' ' << d;
    cout << '\n' << lows.size();
    for (int d : lows) cout << ' ' << d;
    cout << '\n';
    return 0;
}
