#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, c;
    if (scanf("%d %d", &n, &c) != 2) return 0;
    queue<long long> waiting;   // when each waiting customer will start
    long long busyUntil = 0, maxWait = 0;
    int served = 0, gone = 0;
    for (int i = 0; i < n; i++) {
        long long t, s;
        scanf("%lld %lld", &t, &s);
        while (!waiting.empty() && waiting.front() <= t) waiting.pop();
        long long st;
        if (busyUntil <= t) {
            st = t;
        } else if ((int)waiting.size() < c) {
            st = busyUntil;
            waiting.push(st);
        } else {
            gone++;
            continue;
        }
        served++;
        busyUntil = st + s;
        maxWait = max(maxWait, st - t);
    }
    printf("%d %d %lld %lld\n", served, gone, busyUntil, maxWait);
}
