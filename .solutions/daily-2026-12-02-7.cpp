#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> h(n);
    for (auto& x : h) cin >> x;
    int i = 0, j = n - 1;
    long long best = 0;
    while (i < j) {
        long long area = (long long)(j - i) * min(h[i], h[j]);
        best = max(best, area);
        if (h[i] < h[j]) i++;
        else j--;
    }
    cout << best << '\n';
    return 0;
}
