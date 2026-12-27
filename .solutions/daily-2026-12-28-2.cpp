#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    int lo = INT_MAX, hi = INT_MIN;
    for (int i = 0; i < n; i++) {
        string ap, hm;
        cin >> ap >> hm;
        int hh = stoi(hm.substr(0, 2)), mm = stoi(hm.substr(3, 2));
        int hour;
        if (ap == "AM") hour = (hh == 12) ? 0 : hh;
        else hour = (hh == 12) ? 12 : hh + 12;
        int t = hour * 60 + mm;
        lo = min(lo, t);
        hi = max(hi, t);
        printf("%02d:%02d\n", t / 60, t % 60);
    }
    printf("%d\n", hi - lo);
    return 0;
}
