#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, g;
    cin >> n >> g;
    int bal = 0, best = 0, rejected = 0, first = -1;
    for (int day = 1; day <= n; day++) {
        string kind;
        int x;
        cin >> kind >> x;
        if (kind == "IN") bal += x;
        else if (bal >= x) bal -= x;
        else rejected++;
        best = max(best, bal);
        if (first == -1 && bal >= g) first = day;
    }
    cout << bal << "\n" << best << "\n" << rejected << "\n" << first << "\n";
    return 0;
}
