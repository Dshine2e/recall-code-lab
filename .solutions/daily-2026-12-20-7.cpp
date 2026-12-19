#include <bits/stdc++.h>
using namespace std;

int main() {
    string s, p;
    cin >> s >> p;
    int n = s.size(), m = p.size();
    if (m > n) { cout << 0 << "\n"; return 0; }
    array<int, 26> need{}, win{};
    for (char c : p) need[c - 'a']++;
    for (int i = 0; i < m; i++) win[s[i] - 'a']++;
    int cnt = 0, first = -1, last = -1;
    for (int st = 0; ; st++) {
        if (win == need) {  // 26칸 비교
            cnt++;
            if (first < 0) first = st + 1;
            last = st + 1;
        }
        if (st + m >= n) break;
        win[s[st] - 'a']--;
        win[s[st + m] - 'a']++;
    }
    cout << cnt << "\n";
    if (cnt) cout << first << " " << last << "\n";
    return 0;
}
