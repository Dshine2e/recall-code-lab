#include <bits/stdc++.h>
using namespace std;

long long rev(long long x) {
    long long r = 0;
    while (x > 0) { r = r * 10 + x % 10; x /= 10; }
    return r;
}

int main() {
    int t;
    cin >> t;
    while (t--) {
        long long x;
        cin >> x;
        int steps = 0;
        while (rev(x) != x && steps < 10) { x += rev(x); steps++; }
        if (rev(x) == x) cout << steps << " " << x << "\n";
        else cout << "FAIL " << x << "\n";
    }
    return 0;
}
