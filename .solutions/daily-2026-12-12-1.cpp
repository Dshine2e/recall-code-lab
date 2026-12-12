#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    long long g;
    cin >> n >> g;
    long long total = 0;
    int goalDays = 0, cur = 0, best = 0, bestStart = 0;
    for (int i = 1; i <= n; i++) {
        long long x;
        cin >> x;
        total += x;
        if (x >= g) {
            goalDays++;
            cur++;
            if (cur > best) {
                best = cur;
                bestStart = i - cur + 1;
            }
        } else {
            cur = 0;
        }
    }
    cout << total << "\n" << goalDays << "\n" << best << " " << bestStart << "\n";
    return 0;
}
