#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    cin >> n;
    vector<long long> b(n);
    long long sum = 0;
    int best = 0;
    for (int i = 0; i < n; i++) {
        long long u;
        cin >> u;
        long long lim[3] = {200, 400, LLONG_MAX};
        long long price[3] = {100, 200, 300};
        long long prev = 0, t = 0;
        for (int k = 0; k < 3; k++) {
            if (u <= prev) break;
            long long take = min(u, lim[k]) - prev;
            t += take * price[k];
            prev = lim[k];
        }
        b[i] = t;
        sum += t;
        if (b[i] > b[best]) best = i;
    }
    for (int i = 0; i < n; i++) cout << b[i] << "\n";
    cout << sum << " " << best + 1 << "\n";
}
