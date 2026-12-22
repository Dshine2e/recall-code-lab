#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, d;
    cin >> n >> d;
    vector<int> w(n);
    for (auto &x : w) cin >> x;
    int cnt = 0, best = -1, bi = -1, bj = -1;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if (abs(w[i] - w[j]) <= d) {
                cnt++;
                if (w[i] + w[j] > best) { best = w[i] + w[j]; bi = i + 1; bj = j + 1; }
            }
    cout << cnt << "\n";
    if (cnt) cout << bi << " " << bj << "\n"; else cout << -1 << "\n";
}
