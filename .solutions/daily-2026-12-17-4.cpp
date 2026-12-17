#include <bits/stdc++.h>
using namespace std;
int main() {
    int q;
    scanf("%d", &q);
    vector<int> qs(q);
    int m = 1;
    for (auto &x : qs) { scanf("%d", &x); m = max(m, x); }
    vector<int> phi(m + 1);
    for (int i = 0; i <= m; i++) phi[i] = i;
    for (int p = 2; p <= m; p++)
        if (phi[p] == p)
            for (int x = p; x <= m; x += p) phi[x] -= phi[x] / p;
    vector<long long> acc(m + 1);
    long long s = 1;
    for (int i = 1; i <= m; i++) { s += phi[i]; acc[i] = s; }
    string out;
    for (int n : qs) { out += to_string(acc[n]); out += '\n'; }
    fputs(out.c_str(), stdout);
}
