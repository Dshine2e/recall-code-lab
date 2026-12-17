#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, k;
    if (scanf("%d %d", &n, &k) != 2) return 0;
    priority_queue<long long> pq;
    for (int i = 0; i < n; i++) { long long x; if (scanf("%lld", &x) != 1) return 0; pq.push(x); }
    for (int i = 0; i < k; i++) {
        long long x = pq.top(); pq.pop();
        pq.push(x - x / 2);
    }
    long long top = pq.top(), s = 0;
    while (!pq.empty()) { s += pq.top(); pq.pop(); }
    printf("%lld\n%lld\n", s, top);
}
