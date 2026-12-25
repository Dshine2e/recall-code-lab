#include <bits/stdc++.h>
using namespace std;

long long g(long long a, long long b) { return b ? g(b, a % b) : a; }

int main() {
    int n;
    cin >> n;
    long long p = 0, q = 1;
    for (int i = 0; i < n; i++) {
        long long a, b;
        cin >> a >> b;
        long long l = q / g(q, b) * b;   // 두 분모의 최소공배수
        p = p * (l / q) + a * (l / b);
        q = l;
        long long k = g(p, q);
        p /= k; q /= k;
    }
    if (q == 1) cout << p << "\n"; else cout << p << "/" << q << "\n";
    long long w = p / q, r = p % q;
    if (r == 0) cout << w << "\n";
    else if (w == 0) cout << r << "/" << q << "\n";
    else cout << w << " " << r << "/" << q << "\n";
}
