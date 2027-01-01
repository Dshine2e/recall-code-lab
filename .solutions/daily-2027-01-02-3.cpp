#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (auto &x : a) cin >> x;
    // brute force: for each i, max over j != i
    for (int i = 0; i < n; i++) {
        int best = -1;
        for (int j = 0; j < n; j++)
            if (j != i) best = max(best, a[j]);
        cout << best << (i + 1 < n ? " " : "\n");
    }
    int mx = *max_element(a.begin(), a.end());
    int pos = int(find(a.begin(), a.end(), mx) - a.begin());
    cout << pos + 1 << " " << count(a.begin(), a.end(), mx) << "\n";
    return 0;
}
