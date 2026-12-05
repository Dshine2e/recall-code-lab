#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, s;
    cin >> n >> s;
    vector<int> a(n);
    for (auto &v : a) cin >> v;
    int cnt = 0, longest = 0;
    for (int i = 0; i < n; i++) {
        int total = 0;
        for (int j = i; j < n; j++) {
            total += a[j];
            if (total == s) {
                cnt++;
                longest = max(longest, j - i + 1);
            }
        }
    }
    cout << cnt << ' ' << longest << '\n';
}
