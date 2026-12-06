#include <bits/stdc++.h>
using namespace std;

int main() {
    const int seg[10] = {6, 2, 5, 5, 4, 5, 6, 3, 7, 6};
    int n;
    cin >> n;
    long long total = 0;
    long long bestNum = -1;
    int best = -1;
    for (int i = 0; i < n; i++) {
        long long x;
        cin >> x;
        int c = 0;
        if (x == 0) c = seg[0];
        long long y = x;
        while (y > 0) {
            c += seg[y % 10];
            y /= 10;
        }
        total += c;
        if (c > best) {
            best = c;
            bestNum = x;
        }
    }
    cout << total << "\n" << bestNum << " " << best << "\n";
    return 0;
}
