#include <bits/stdc++.h>
using namespace std;

int ds(int x) {
    int s = 0;
    while (x > 0) { s += x % 10; x /= 10; }
    return s;
}

int main() {
    int h, m;
    cin >> h >> m;
    int cnt = 0, fh = -1, fm = -1, lh = -1, lm = -1;
    for (int a = 0; a < h; a++) {
        for (int b = 0; b < m; b++) {
            if (ds(a) == ds(b)) {
                cnt++;
                if (fh < 0) { fh = a; fm = b; }
                lh = a; lm = b;
            }
        }
    }
    printf("%d\n%02d:%02d\n%02d:%02d\n", cnt, fh, fm, lh, lm);
    return 0;
}
