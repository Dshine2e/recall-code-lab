#include <bits/stdc++.h>
using namespace std;

int main() {
    int t;
    cin >> t;
    while (t--) {
        long long x;
        cin >> x;
        long long n = x;
        vector<string> parts;
        long long cnt = 1;
        for (long long p = 2; p * p <= n; p++) {
            if (n % p != 0) continue;
            int e = 0;
            while (n % p == 0) { n /= p; e++; }
            parts.push_back(e > 1 ? to_string(p) + "^" + to_string(e) : to_string(p));
            cnt *= e + 1;
        }
        if (n > 1) { parts.push_back(to_string(n)); cnt *= 2; }
        cout << x << " =";
        for (size_t i = 0; i < parts.size(); i++) cout << (i ? " * " : " ") << parts[i];
        cout << '\n' << cnt << '\n';
    }
    return 0;
}
