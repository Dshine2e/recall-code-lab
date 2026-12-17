#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    for (auto& x : a) cin >> x;
    sort(a.begin(), a.end());
    string out;
    while (q--) {
        int lo, hi;
        cin >> lo >> hi;
        int i = lower_bound(a.begin(), a.end(), lo) - a.begin();
        int j = upper_bound(a.begin(), a.end(), hi) - a.begin();
        if (i >= j) out += "0 -1 -1\n";
        else out += to_string(j - i) + " " + to_string(a[i]) + " " + to_string(a[j - 1]) + "\n";
    }
    cout << out;
    return 0;
}
