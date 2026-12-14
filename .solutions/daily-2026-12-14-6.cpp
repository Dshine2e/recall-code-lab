#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    string s;
    cin >> s;
    vector<int> flip(n + 2, 0);  // XOR 차분: 시작과 끝 다음에서 뒤집힘 표시를 바꾼다
    for (int k = 0; k < m; k++) {
        int l, r;
        cin >> l >> r;
        flip[l] ^= 1;
        flip[r + 1] ^= 1;
    }
    string res(n, '0');
    int par = 0, cnt = 0, run = 0, bl = 0, bs = 0;
    for (int i = 1; i <= n; i++) {
        par ^= flip[i];
        int on = (s[i - 1] - '0') ^ par;
        res[i - 1] = char('0' + on);
        if (on) {
            cnt++;
            run++;
            if (run > bl) { bl = run; bs = i - run + 1; }
        } else run = 0;
    }
    cout << res << '\n' << cnt << '\n' << bl << ' ' << bs << '\n';
    return 0;
}
