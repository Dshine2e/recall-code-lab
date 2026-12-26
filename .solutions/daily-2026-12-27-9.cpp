#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; cin >> n;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    // best[k-1]: 뒤쪽에서 길이 k 인 증가 수열을 시작할 수 있는 첫 값 가운데 가장 큰 값 (k 가 커질수록 작아짐)
    vector<long long> best;
    vector<int> st(n);
    for (int i = n - 1; i >= 0; i--) {
        int lo = 0, hi = best.size();   // best[j] <= a[i] 인 첫 j
        while (lo < hi) { int mid = (lo + hi) / 2; if (best[mid] <= a[i]) hi = mid; else lo = mid + 1; }
        st[i] = lo + 1;
        if (lo == (int)best.size()) best.push_back(a[i]); else best[lo] = max(best[lo], a[i]);
    }
    int L = best.size();
    vector<vector<int>> g(L + 1);
    for (int i = 0; i < n; i++) g[st[i]].push_back(i);
    vector<int> res;
    int p = -1; long long v = LLONG_MIN;
    for (int k = L; k >= 1; k--) {
        auto &G = g[k];
        int s = upper_bound(G.begin(), G.end(), p) - G.begin();
        while (a[G[s]] <= v) s++;   // 실제로는 바로 첫 후보가 맞지만 안전하게 확인
        p = G[s]; v = a[p];
        res.push_back(p + 1);
    }
    string out = to_string(L) + "\n";
    for (size_t i = 0; i < res.size(); i++) { if (i) out += ' '; out += to_string(res[i]); }
    out += '\n';
    cout << out;
}
