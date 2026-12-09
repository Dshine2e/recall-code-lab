#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> h(n);
    for (auto &x : h) cin >> x;
    int hi = *max_element(h.begin(), h.end());
    int lo = *min_element(h.begin(), h.end());
    // 한 번 훑으며 가장 최근의 최고점·최저점 위치를 기억
    int lastHi = -1, lastLo = -1, best = INT_MAX;
    for (int i = 0; i < n; i++) {
        if (h[i] == hi) lastHi = i;
        if (h[i] == lo) lastLo = i;
        if (lastHi >= 0 && lastLo >= 0) best = min(best, abs(lastHi - lastLo));
    }
    cout << hi << " " << lo << "\n" << best << "\n";
    return 0;
}
