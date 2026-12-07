#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    while (n--) {
        int a1, b1, a2, b2;
        cin >> a1 >> b1 >> a2 >> b2;
        int lo = max(a1, a2), hi = min(b1, b2);
        string r;
        if (a1 == a2 && b1 == b2) r = "SAME";
        else if (a1 <= a2 && b2 <= b1) r = "FIRST";
        else if (a2 <= a1 && b1 <= b2) r = "SECOND";
        else if (lo < hi) r = "OVERLAP";
        else if (lo == hi) r = "TOUCH";
        else r = "APART";
        cout << r << '\n';
    }
    return 0;
}
