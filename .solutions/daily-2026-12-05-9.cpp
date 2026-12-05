#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> a(n);
    for (auto &v : a) cin >> v;
    vector<int> f(n), g(n);
    vector<long long> tails;
    for (int i = 0; i < n; i++) {
        auto it = lower_bound(tails.begin(), tails.end(), a[i]);
        f[i] = int(it - tails.begin()) + 1;
        if (it == tails.end()) tails.push_back(a[i]);
        else *it = a[i];
    }
    // 뒤에서부터: i 에서 시작하는 가장 긴 증가 수열 = 뒤집은 수열에서 감소하는 쪽
    tails.clear();
    for (int i = n - 1; i >= 0; i--) {
        long long v = -a[i];
        auto it = lower_bound(tails.begin(), tails.end(), v);
        g[i] = int(it - tails.begin()) + 1;
        if (it == tails.end()) tails.push_back(v);
        else *it = v;
    }
    int L = *max_element(f.begin(), f.end());
    vector<int> cntLevel(L + 1, 0);
    int some = 0;
    for (int i = 0; i < n; i++)
        if (f[i] + g[i] - 1 == L) { some++; cntLevel[f[i]]++; }
    vector<int> must;
    for (int i = 0; i < n; i++)
        if (f[i] + g[i] - 1 == L && cntLevel[f[i]] == 1) must.push_back(i + 1);
    cout << L << '\n' << some << '\n' << must.size();
    for (int x : must) cout << ' ' << x;
    cout << '\n';
}
