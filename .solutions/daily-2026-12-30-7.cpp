#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<int> a(n);
    for (auto &x : a) cin >> x;
    // 시작점 l 마다 모든 작가가 들어오는 가장 짧은 끝 r 을 찾는다(r 은 줄지 않음)
    vector<int> cnt(m + 1, 0);
    int have = 0, r = 0;  // [l, r) 창
    int best = INT_MAX, bl = -1;
    for (int l = 0; l < n; l++) {
        while (r < n && have < m) {
            if (cnt[a[r]]++ == 0) have++;
            r++;
        }
        if (have < m) break;
        if (r - l < best) { best = r - l; bl = l; }
        if (--cnt[a[l]] == 0) have--;
    }
    if (bl == -1) cout << -1 << "\n";
    else cout << best << " " << bl + 1 << "\n";
    return 0;
}
