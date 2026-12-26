#include <bits/stdc++.h>
using namespace std;
int main() {
    string s;
    cin >> s;
    int x = 0, y = 0, back = 0, best = -1, step = 0;
    for (int i = 0; i < (int)s.size(); i++) {
        char c = s[i];
        if (c == 'N') y++;
        else if (c == 'S') y--;
        else if (c == 'E') x++;
        else x--;
        if (x == 0 && y == 0) back++;
        int d = abs(x) + abs(y);
        if (d > best) { best = d; step = i + 1; }
    }
    cout << x << ' ' << y << '\n' << back << '\n' << best << ' ' << step << '\n';
}
