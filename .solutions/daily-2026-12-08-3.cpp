#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

ll n;
ll msum(ll k) {
    ll m = n / k;
    return k * (m * (m + 1) / 2);
}

int main() {
    ll a, b;
    cin >> n >> a >> b;
    ll g = __gcd(a, b);
    ll l = a / g * b;
    ll ca = n / a, cb = n / b, cl = n / l;
    cout << ca - cl << " " << cb - cl << " " << cl << " " << n - ca - cb + cl << "\n";
    cout << n * (n + 1) / 2 - msum(a) - msum(b) + msum(l) << "\n";
    return 0;
}
