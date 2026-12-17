#include <bits/stdc++.h>
using namespace std;
int main() {
    int L, P, A;
    cin >> L >> P >> A;
    int cnt = 0, bw = -1, bh = -1;
    for (int w = 1; w <= L; w++)
        for (int h = 1; h <= L; h++)
            if (2 * (w + h) <= P && w * h >= A) {
                cnt++;
                if (bw == -1 || w * h > bw * bh) { bw = w; bh = h; }
            }
    printf("%d\n", cnt);
    if (bw == -1) printf("-1\n"); else printf("%d %d\n", bw, bh);
}
