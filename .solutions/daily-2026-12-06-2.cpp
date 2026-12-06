#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    long long c;
    cin >> n >> c;
    long long tank = c, overflow = 0, shortAmount = 0;
    int shortDays = 0;
    for (int i = 0; i < n; i++) {
        long long r, u;
        cin >> r >> u;
        tank = tank + r;
        if (tank > c) {
            overflow += tank - c;
            tank = c;
        }
        if (u > tank) {
            shortDays++;
            shortAmount += u - tank;
            tank = 0;
        } else {
            tank -= u;
        }
    }
    cout << tank << "\n" << overflow << "\n" << shortDays << " " << shortAmount << "\n";
    return 0;
}
