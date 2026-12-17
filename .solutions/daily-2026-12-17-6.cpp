#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, k;
    if (scanf("%d %d", &n, &k) != 2) return 0;
    vector<long long> t(n);
    vector<char> ty(n);
    for (int i = 0; i < n; i++) {
        char buf[4];
        if (scanf("%lld %3s", &t[i], buf) != 2) return 0;
        ty[i] = buf[0];
    }
    vector<long long> ans(n);
    queue<int> fq, gq;
    int i = 0, streak = 0;
    long long now = 0;
    for (int done = 0; done < n; done++) {
        if (fq.empty() && gq.empty() && now < t[i]) now = t[i];
        while (i < n && t[i] <= now) {
            if (ty[i] == 'F') fq.push(i); else gq.push(i);
            i++;
        }
        if (!fq.empty() && (streak < k || gq.empty())) {
            ans[fq.front()] = now; fq.pop(); streak++;
        } else {
            ans[gq.front()] = now; gq.pop(); streak = 0;
        }
        now++;
    }
    string out;
    for (auto v : ans) { out += to_string(v); out += '\n'; }
    fputs(out.c_str(), stdout);
}
