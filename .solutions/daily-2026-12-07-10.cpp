#include <bits/stdc++.h>
using namespace std;

struct Fenwick {
    int n;
    vector<int> t;
    Fenwick(int n) : n(n), t(n + 1, 0) {}
    void add(int i) { for (; i <= n; i += i & -i) t[i]++; }
    int sum(int i) const { int s = 0; for (; i > 0; i -= i & -i) s += t[i]; return s; }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> h(n);
    for (auto& x : h) cin >> x;
    vector<long long> v = h;
    sort(v.begin(), v.end());
    v.erase(unique(v.begin(), v.end()), v.end());
    int k = v.size();
    vector<int> a(n);
    for (int i = 0; i < n; i++) a[i] = lower_bound(v.begin(), v.end(), h[i]) - v.begin() + 1;
    vector<long long> ll(n), lg(n), rl(n), rg(n);
    Fenwick f1(k);
    for (int j = 0; j < n; j++) {
        ll[j] = f1.sum(a[j] - 1);
        lg[j] = j - f1.sum(a[j]);
        f1.add(a[j]);
    }
    Fenwick f2(k);
    for (int j = n - 1; j >= 0; j--) {
        int seen = n - 1 - j;
        rl[j] = f2.sum(a[j] - 1);
        rg[j] = seen - f2.sum(a[j]);
        f2.add(a[j]);
    }
    long long up = 0, down = 0;
    for (int j = 0; j < n; j++) {
        up += ll[j] * rg[j];
        down += lg[j] * rl[j];
    }
    cout << up << '\n' << down << '\n';
    return 0;
}
