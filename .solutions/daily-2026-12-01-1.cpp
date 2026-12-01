#include <bits/stdc++.h>
using namespace std;

long long g(long long a, long long b) { while (b) { long long t = a % b; a = b; b = t; } return a; }

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        long long a, b;
        cin >> a >> b;
        long long l = a / g(a, b) * b;
        cout << l << ' ' << l / a << ' ' << l / b << '\n';
    }
    return 0;
}
