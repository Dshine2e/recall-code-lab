#include <bits/stdc++.h>
using namespace std;

bool canMove(char p, const string& a, const string& b) {
    int c1 = a[0] - 'a', r1 = a[1] - '0';
    int c2 = b[0] - 'a', r2 = b[1] - '0';
    int dc = c2 - c1, dr = r2 - r1;
    int x = abs(dc), y = abs(dr);
    if (x == 0 && y == 0) return false;
    switch (p) {
        case 'K': return x <= 1 && y <= 1;
        case 'Q': return x == 0 || y == 0 || x == y;
        case 'R': return x == 0 || y == 0;
        case 'B': return x == y;
        case 'N': return (x == 1 && y == 2) || (x == 2 && y == 1);
        default:
            if (dc != 0) return false;
            if (dr == 1) return true;
            return dr == 2 && r1 == 2;
    }
}

int main() {
    int n;
    cin >> n;
    int yes = 0;
    for (int i = 0; i < n; i++) {
        string p, a, b;
        cin >> p >> a >> b;
        bool ok = canMove(p[0], a, b);
        if (ok) yes++;
        cout << (ok ? "YES" : "NO") << '\n';
    }
    cout << yes << '\n';
}
