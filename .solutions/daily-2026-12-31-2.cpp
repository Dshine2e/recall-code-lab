#include <bits/stdc++.h>
using namespace std;

bool isPrime(int x) {
    if (x < 2) return false;
    for (int d = 2; (long long)d * d <= x; d++)
        if (x % d == 0) return false;
    return true;
}

int main() {
    int a, b;
    cin >> a >> b;
    int cnt = 0, prev = -1, best = -1, bp = 0, bq = 0, twins = 0;
    for (int x = a; x <= b; x++) {
        if (!isPrime(x)) continue;
        cnt++;
        if (prev != -1) {
            int g = x - prev;
            if (g > best) { best = g; bp = prev; bq = x; }
            if (g == 2) twins++;
        }
        prev = x;
    }
    cout << cnt << '\n';
    if (best < 0) cout << -1 << '\n';
    else cout << best << ' ' << bp << ' ' << bq << '\n';
    cout << twins << '\n';
    return 0;
}
