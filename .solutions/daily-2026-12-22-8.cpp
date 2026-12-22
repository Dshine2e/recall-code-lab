#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> t(n), w(n);
    for (int i = 0; i < n; i++) cin >> t[i] >> w[i];
    vector<int> ord(n);
    iota(ord.begin(), ord.end(), 0);
    sort(ord.begin(), ord.end(), [&](int i, int j) {
        long long a = t[i] * w[j], b = t[j] * w[i];
        if (a != b) return a < b;
        return i < j;
    });
    long long now = 0, total = 0;
    for (int i : ord) {
        now += t[i];
        total += w[i] * now;
    }
    string out = to_string(total) + "\n";
    for (int k = 0; k < n; k++) out += to_string(ord[k] + 1) + (k + 1 < n ? " " : "\n");
    cout << out;
    return 0;
}
