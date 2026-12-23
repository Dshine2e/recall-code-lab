#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
vector<ll> sumsMod(const vector<ll>& v, ll m) {
    vector<ll> s = {0};
    for (ll x : v) {
        x %= m;
        size_t k = s.size();
        for (size_t i = 0; i < k; i++) s.push_back((s[i] + x) % m);
    }
    return s;
}
int main() {
    int n;
    ll m;
    cin >> n >> m;
    vector<ll> a(n);
    for (auto& x : a) cin >> x;
    int half = n / 2;
    vector<ll> A = sumsMod(vector<ll>(a.begin(), a.begin() + half), m);
    vector<ll> B = sumsMod(vector<ll>(a.begin() + half, a.end()), m);
    sort(A.begin(), A.end());
    sort(B.begin(), B.end());
    ll best = -1;
    int j = (int)B.size() - 1;
    for (ll x : A) {
        while (B[j] > m - 1 - x) j--;
        best = max(best, x + B[j]);
    }
    ll ways = 0;
    for (ll x : A) {
        ll t = ((best - x) % m + m) % m;
        auto r = equal_range(B.begin(), B.end(), t);
        ways += r.second - r.first;
    }
    if (best == 0) ways--;
    cout << best << "\n" << ways << "\n";
}
