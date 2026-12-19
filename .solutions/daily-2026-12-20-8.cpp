#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<long long> a(n);
    for (auto &x : a) if (scanf("%lld", &x) != 1) return 0;
    vector<long long> s = a;
    sort(s.begin(), s.end());                 // 오름차순 (중복 포함)
    vector<long long> u = s;
    u.erase(unique(u.begin(), u.end()), u.end());  // 서로 다른 값
    int k = u.size();
    string out = to_string(k) + "\n";
    for (int i = 0; i < n; i++) {
        long long v = a[i];
        int distinctGreater = u.end() - upper_bound(u.begin(), u.end(), v);
        int greater = s.end() - upper_bound(s.begin(), s.end(), v);
        out += to_string(distinctGreater + 1) + " " + to_string(greater + 1) + "\n";
    }
    fputs(out.c_str(), stdout);
    return 0;
}
