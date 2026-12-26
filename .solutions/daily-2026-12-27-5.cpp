#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, m, k;
    scanf("%d %d %d", &n, &m, &k);
    vector<long long> a(n), b(m);
    for (auto &x : a) scanf("%lld", &x);
    for (auto &x : b) scanf("%lld", &x);
    sort(a.begin(), a.end()); sort(b.begin(), b.end());
    // 방문 표시 없이: (i, 0) 을 처음에 모두 넣고 꺼낼 때 j 만 늘림
    typedef tuple<long long, int, int> T;
    priority_queue<T, vector<T>, greater<T>> pq;
    for (int i = 0; i < min(n, k); i++) pq.push(T(a[i] + b[0], i, 0));
    string out;
    for (int t = 0; t < k; t++) {
        auto [s, i, j] = pq.top(); pq.pop();
        if (t) out += ' ';
        out += to_string(s);
        if (j + 1 < m) pq.push(T(a[i] + b[j + 1], i, j + 1));
    }
    puts(out.c_str());
}
