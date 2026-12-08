#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int n;
vector<ll> a;

ll countAtMost(ll x) {
    int i = 0, j = n - 1;
    ll cnt = 0;
    while (i < j) {
        if (a[i] + a[j] <= x) {
            cnt += j - i;
            i++;
        } else {
            j--;
        }
    }
    return cnt;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ll lo, hi;
    cin >> n >> lo >> hi;
    a.resize(n);
    for (auto& x : a) cin >> x;
    sort(a.begin(), a.end());
    cout << countAtMost(hi) - countAtMost(lo - 1) << "\n";
    return 0;
}
