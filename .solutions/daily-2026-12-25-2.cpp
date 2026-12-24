#include <bits/stdc++.h>
using namespace std;

bool isPrime(long long x) {
    if (x < 2) return false;
    for (long long d = 2; d * d <= x; d++)
        if (x % d == 0) return false;
    return true;
}

int main() {
    int q;
    cin >> q;
    while (q--) {
        long long n;
        cin >> n;
        if (isPrime(n)) {
            cout << "PRIME\n";
            continue;
        }
        long long lo = n - 1, hi = n + 1;
        while (!isPrime(lo)) lo--;
        while (!isPrime(hi)) hi++;
        long long near = (n - lo <= hi - n) ? lo : hi;
        cout << lo << " " << hi << " " << near << "\n";
    }
    return 0;
}
