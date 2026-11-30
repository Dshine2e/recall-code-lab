#include <bits/stdc++.h>
using namespace std;
int main() {
    int x1, y1, x2, y2, n;
    cin >> x1 >> y1 >> x2 >> y2 >> n;
    int lx = min(x1, x2), rx = max(x1, x2), ly = min(y1, y2), ry = max(y1, y2);
    int a = 0, b = 0, c = 0;
    for (int i = 0; i < n; i++) {
        int x, y;
        cin >> x >> y;
        if (x < lx || x > rx || y < ly || y > ry) { cout << "OUT\n"; c++; }
        else if (x == lx || x == rx || y == ly || y == ry) { cout << "EDGE\n"; b++; }
        else { cout << "IN\n"; a++; }
    }
    cout << a << ' ' << b << ' ' << c << '\n';
}
