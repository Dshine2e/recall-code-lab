#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> a(n);
    for (auto& v : a) cin >> v;
    sort(a.begin(), a.end());
    vector<long long> pre(n + 1, 0);
    for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + a[i];
    string out;
    while (q--) {
        long long b;
        cin >> b;
        int k = int(upper_bound(pre.begin(), pre.end(), b) - pre.begin()) - 1;
        out += to_string(k) + ' ' + to_string(b - pre[k]) + '\n';
    }
    cout << out;
    return 0;
}
