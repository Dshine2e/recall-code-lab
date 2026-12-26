#include <bits/stdc++.h>
using namespace std;
int main() {
    int n; string s;
    cin >> n >> s;
    // 키: (S-C, C-V) 를 하나의 long long 으로 묶음
    auto enc = [&](long long a, long long b) { return (a + 300000) * 1000000LL + (b + 300000); };
    unordered_map<long long, pair<int, long long>> mp; // 처음 위치, 나온 횟수
    mp.reserve(1 << 19);
    long long a = 0, b = 0, total = 0;
    mp[enc(0, 0)] = {0, 1};
    int best = 0, start = -1;
    for (int j = 1; j <= n; j++) {
        char c = s[j - 1];
        if (c == 'S') a++;
        else if (c == 'C') { a--; b++; }
        else b--;
        long long k = enc(a, b);
        auto it = mp.find(k);
        if (it == mp.end()) mp[k] = {j, 1};
        else {
            total += it->second.second;
            it->second.second++;
            if (j - it->second.first > best) { best = j - it->second.first; start = it->second.first + 1; }
        }
    }
    cout << total << '\n';
    if (best == 0) cout << -1 << '\n'; else cout << best << ' ' << start << '\n';
}
