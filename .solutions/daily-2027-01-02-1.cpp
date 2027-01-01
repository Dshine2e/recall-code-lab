#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    cin >> s;
    int h = 0, mountains = 0, valleys = 0, best = 0, bestStep = 0;
    for (int i = 0; i < (int)s.size(); i++) {
        int before = h;
        h += (s[i] == 'U') ? 1 : -1;
        if (h == 0 && before == 1) mountains++;
        if (h == 0 && before == -1) valleys++;
        if (h > best) {
            best = h;
            bestStep = i + 1;
        }
    }
    cout << mountains << "\n" << valleys << "\n" << best << " " << bestStep << "\n";
    return 0;
}
