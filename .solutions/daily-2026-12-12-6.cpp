#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long q;
    cin >> n >> q;
    vector<long long> a(n), rem(n), done(n);
    for (int i = 0; i < n; i++) cin >> a[i] >> rem[i];
    queue<int> line;
    long long t = 0;  // 시각은 10^9 + 합계(최대 2*10^14)까지 커짐
    int nxt = 0, finished = 0;
    while (finished < n) {
        if (line.empty()) t = max(t, a[nxt]);
        while (nxt < n && a[nxt] <= t) line.push(nxt++);
        int cur = line.front();
        line.pop();
        long long run = min(q, rem[cur]);
        t += run;
        rem[cur] -= run;
        while (nxt < n && a[nxt] <= t) line.push(nxt++);
        if (rem[cur] > 0) line.push(cur);
        else { done[cur] = t; finished++; }
    }
    string out;
    for (int i = 0; i < n; i++) { out += to_string(done[i]); out += '\n'; }
    cout << out;
    return 0;
}
