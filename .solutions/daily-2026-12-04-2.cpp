#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    long long total = 0, night = 0;
    for (int i = 0; i < n; i++) {
        string a, b;
        cin >> a >> b;
        int s = stoi(a.substr(0, 2)) * 60 + stoi(a.substr(3, 2));
        int e = stoi(b.substr(0, 2)) * 60 + stoi(b.substr(3, 2));
        int len = ((e - s) % 1440 + 1440) % 1440;
        total += len;
        // 22:00~24:00 과 00:00~06:00 을 이틀치 펼쳐서 겹침 계산
        for (int day = 0; day < 2; day++) {
            int base = day * 1440;
            int segs[2][2] = {{base + 0, base + 360}, {base + 1320, base + 1440}};
            for (auto &sg : segs) {
                int lo = max(s, sg[0]), hi = min(s + len, sg[1]);
                if (hi > lo) night += hi - lo;
            }
        }
    }
    printf("%lld:%02lld\n", total / 60, total % 60);
    printf("%lld:%02lld\n", night / 60, night % 60);
    return 0;
}
