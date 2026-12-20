#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> h(n);
    for (auto &x : h) cin >> x;
    int hiD = -1, hiI = 0, loD = INT_MAX, loI = 0;
    for (int i = 0; i < n; i++) {
        int d = abs(h[i] - h[(i + 1) % n]);
        if (d > hiD) { hiD = d; hiI = i; }
        if (d < loD) { loD = d; loI = i; }
    }
    printf("%d %d %d\n", hiD, hiI + 1, (hiI + 1) % n + 1);
    printf("%d %d %d\n", loD, loI + 1, (loI + 1) % n + 1);
    return 0;
}
