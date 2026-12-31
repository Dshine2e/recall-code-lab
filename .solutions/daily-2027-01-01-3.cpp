#include <bits/stdc++.h>
using namespace std;

long long g(long long a, long long b) { while (b) { long long t = a % b; a = b; b = t; } return a; }

int main() {
    int n;
    long long L;
    cin >> n >> L;
    long long cur = 1;
    bool over = false;
    for (int i = 0; i < n; i++) {
        long long x;
        cin >> x;
        if (over) continue;
        cur = cur / g(cur, x) * x;
        if (cur > L) over = true;
    }
    if (over) cout << -1 << "\n" << 0 << "\n";
    else cout << cur << "\n" << L / cur << "\n";
    return 0;
}
