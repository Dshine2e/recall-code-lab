#include <bits/stdc++.h>
using namespace std;
const long long MOD = 1000000007LL;

int m;
vector<int> tl;
vector<long long> tc;

void merge(int& L, long long& C, int l, long long c) {
    if (l > L) { L = l; C = c; }
    else if (l == L) C = (C + c) % MOD;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> a(n);
    for (auto& v : a) cin >> v;
    vector<long long> vals(a);
    sort(vals.begin(), vals.end());
    vals.erase(unique(vals.begin(), vals.end()), vals.end());
    m = vals.size();
    tl.assign(m + 1, 0);
    tc.assign(m + 1, 0);
    int bestL = 0;
    long long bestC = 0;
    for (int k = 0; k < n; k++) {
        int r = lower_bound(vals.begin(), vals.end(), a[k]) - vals.begin() + 1;
        int L = 0;
        long long C = 1;
        for (int i = r - 1; i > 0; i -= i & -i)
            if (tl[i] > 0) merge(L, C, tl[i], tc[i]);
        L += 1;
        merge(bestL, bestC, L, C);
        for (int i = r; i <= m; i += i & -i) merge(tl[i], tc[i], L, C);
    }
    cout << bestL << ' ' << bestC << '\n';
    return 0;
}
