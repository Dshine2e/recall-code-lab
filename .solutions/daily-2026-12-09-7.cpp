#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> h(n + 1);
    for (int i = 1; i <= n; i++) cin >> h[i];
    // 이웃한 두 지점 사이를 '칸'으로 보고, 칸마다 정방향 상승량과 하강량을 누적
    vector<long long> rise(n + 1, 0), fall(n + 1, 0);
    for (int i = 2; i <= n; i++) {
        long long d = h[i] - h[i - 1];
        rise[i] = rise[i - 1] + max(0LL, d);
        fall[i] = fall[i - 1] + max(0LL, -d);
    }
    string out;
    while (q--) {
        int s, e;
        cin >> s >> e;
        int lo = min(s, e), hi = max(s, e);
        long long r = rise[hi] - rise[lo], f = fall[hi] - fall[lo];
        if (s > e) swap(r, f);
        out += to_string(r) + " " + to_string(f) + "\n";
    }
    cout << out;
    return 0;
}
