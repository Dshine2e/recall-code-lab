#include <bits/stdc++.h>
using namespace std;
long long g(long long a, long long b) { while (b) { long long t = a % b; a = b; b = t; } return a; }
int main() {
    int n;
    cin >> n;
    while (n--) {
        long long x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;
        long long dx = x2 - x1, dy = y2 - y1;
        long long d = g(llabs(dx), llabs(dy));
        if (d == 0) cout << "1 0 0\n";
        else cout << d + 1 << ' ' << dx / d << ' ' << dy / d << '\n';
    }
}
