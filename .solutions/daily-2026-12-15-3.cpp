#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (auto& x : a) cin >> x;
    // 한 번 훑으며 1등과 2등을 함께 고친다
    int best = INT_MIN, bestPos = -1, bestCnt = 0;
    bool hasSecond = false;
    int second = 0, secondPos = -1;
    for (int i = 0; i < n; i++) {
        int x = a[i];
        if (x > best) {
            if (bestPos != -1) { hasSecond = true; second = best; secondPos = bestPos; }
            best = x; bestPos = i + 1; bestCnt = 1;
        } else if (x == best) {
            bestCnt++;
        } else if (!hasSecond || x > second) {
            hasSecond = true; second = x; secondPos = i + 1;
        }
    }
    cout << best << ' ' << bestPos << ' ' << bestCnt << '\n';
    if (!hasSecond) cout << -1 << '\n';
    else cout << second << ' ' << secondPos << '\n';
    return 0;
}
