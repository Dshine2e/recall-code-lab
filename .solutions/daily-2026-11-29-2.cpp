#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    scanf("%d", &n);
    long long num = 0, den = 1;
    for (int i = 0; i < n; i++) {
        long long a, b;
        scanf("%lld/%lld", &a, &b);
        num = num * b + a * den;
        den = den * b;
        long long g = std::gcd(llabs(num), den);
        num /= g;
        den /= g;
    }
    if (den == 1) printf("%lld\n", num);
    else printf("%lld/%lld\n", num, den);
}
