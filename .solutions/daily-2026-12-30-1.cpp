#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, c;
    cin >> n >> c;
    int level = 0, wasted = 0, shortDays = 0, shortTotal = 0;
    for (int i = 0; i < n; i++) {
        int a, b;
        cin >> a >> b;
        level += a;
        if (level > c) {
            wasted += level - c;
            level = c;
        }
        if (level >= b) {
            level -= b;
        } else {
            shortDays++;
            shortTotal += b - level;
            level = 0;
        }
    }
    cout << level << "\n" << wasted << "\n" << shortDays << " " << shortTotal << "\n";
    return 0;
}
