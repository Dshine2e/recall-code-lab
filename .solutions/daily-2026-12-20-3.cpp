#include <bits/stdc++.h>
using namespace std;

long long mygcd(long long a, long long b) { return b == 0 ? a : mygcd(b, a % b); }

int main() {
    int n;
    long long m;
    cin >> n >> m;
    vector<long long> a(n);
    long long g = 0;
    for (auto &x : a) { cin >> x; g = mygcd(g, x); }
    long long total = 0;
    for (int i = 0; i < n; i++) {
        a[i] /= g;
        total += a[i];
    }
    long long k = (m + total - 1) / total;
    if (k < 1) k = 1;
    cout << g << "\n";
    for (int i = 0; i < n; i++) cout << (i ? " " : "") << a[i];
    cout << "\n" << k << "\n";
    return 0;
}
