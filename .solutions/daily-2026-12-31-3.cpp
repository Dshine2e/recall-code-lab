#include <bits/stdc++.h>
using namespace std;

int main() {
    long long m, a, b, x1, k;
    cin >> m >> a >> b >> x1 >> k;
    vector<long long> first(m, 0), seq(1, 0);
    long long x = x1, i = 1;
    while (first[x] == 0) {
        first[x] = i;
        seq.push_back(x);
        x = (a * x + b) % m;
        i++;
    }
    long long start = first[x], len = i - start;
    long long ans = (k < start) ? seq[k] : seq[start + (k - start) % len];
    cout << start << ' ' << len << '\n' << ans << '\n';
    return 0;
}
