#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> h(n);
    for (auto &x : h) cin >> x;
    // 뒤에서부터 본 최고 고도: sufMax[j] = max(h[j..n-1])
    vector<long long> suf(n);
    suf[n - 1] = h[n - 1];
    for (int j = n - 2; j >= 0; j--) suf[j] = max(suf[j + 1], h[j]);
    // 시작점 i 마다 h[i] <= h[j] 인 가장 먼 j 를 찾는다(suf 는 뒤로 갈수록 작아지거나 같음)
    int best = 0, bi = -1;
    int j = 0;
    long long preMin = LLONG_MAX;
    for (int i = 0; i < n; i++) {
        if (h[i] >= preMin) continue;  // 앞에 더 낮거나 같은 시작점이 있으면 더 넓게 못 감
        preMin = h[i];
        if (j < i) j = i;
        while (j + 1 < n && suf[j + 1] >= h[i]) j++;
        if (j - i > best) {
            best = j - i;
            bi = i;
        }
    }
    if (best == 0) cout << 0 << "\n" << -1 << " " << -1 << "\n";
    else cout << best << "\n" << bi + 1 << " " << bi + best + 1 << "\n";
    return 0;
}
