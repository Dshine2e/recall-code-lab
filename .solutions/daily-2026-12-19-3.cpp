#include <bits/stdc++.h>
using namespace std;

int main() {
    int t;
    cin >> t;
    int primes = 0;
    for (int i = 0; i < t; i++) {
        long long n;
        cin >> n;
        int pairs = 0;
        long long a = 1, b = n;
        for (long long d = 1; d * d <= n; d++) {
            if (n % d == 0) {
                pairs++;
                a = d;
                b = n / d;
            }
        }
        cout << pairs << ' ' << a << ' ' << b << '\n';
        if (n > 1 && pairs == 1) primes++;
    }
    cout << primes << '\n';
}
