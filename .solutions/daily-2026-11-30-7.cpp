#include <bits/stdc++.h>
using namespace std;
// 서로 다른 값과 그 개수로 묶어, 값마다 몇 개를 쓸지 정하는 방식으로 센다
vector<long long> val;
vector<int> cnt;
long long ways = 0;
vector<long long> cur, best;
bool have = false;
void go(int idx, long long remain) {
    if (remain == 0) {
        ways++;
        if (!have) { have = true; best = cur; }
        return;
    }
    if (idx == (int)val.size() || val[idx] > remain) return;
    // 이 값을 많이 쓸수록 사전순으로 앞서므로 많이 쓰는 쪽부터
    int maxUse = min<long long>(cnt[idx], remain / val[idx]);
    for (int u = maxUse; u >= 0; u--) {
        for (int t = 0; t < u; t++) cur.push_back(val[idx]);
        go(idx + 1, remain - u * val[idx]);
        for (int t = 0; t < u; t++) cur.pop_back();
    }
}
int main() {
    int n;
    long long s;
    cin >> n >> s;
    map<long long, int> m;
    for (int i = 0; i < n; i++) { long long x; cin >> x; m[x]++; }
    for (auto& [v, c] : m) { val.push_back(v); cnt.push_back(c); }
    go(0, s);
    cout << ways << '\n';
    if (have) {
        for (size_t i = 0; i < best.size(); i++) cout << best[i] << (i + 1 == best.size() ? '\n' : ' ');
    }
}
