#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    cin >> n;
    long long total = 0;
    int transfers = 0, chain = 0, prev = -1000000, best = -1, bestIdx = 0;
    for (int i = 1; i <= n; i++) {
        int t, d;
        cin >> t >> d;
        int extra = d > 10 ? (d - 10 + 4) / 5 * 100 : 0;
        int fare;
        if (i > 1 && t - prev <= 30 && chain < 3) {
            fare = extra;
            chain++;
            transfers++;
        } else {
            fare = 1200 + extra;
            chain = 0;
        }
        total += fare;
        if (fare > best) { best = fare; bestIdx = i; }
        prev = t;
    }
    cout << total << "\n" << transfers << "\n" << best << " " << bestIdx << "\n";
}
