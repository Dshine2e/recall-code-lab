#include <bits/stdc++.h>
using namespace std;

int hm(const string& s) {
    size_t c = s.find(':');
    return stoi(s.substr(0, c)) * 60 + stoi(s.substr(c + 1));
}

int offsetOf(const string& s) {
    int v = hm(s.substr(1));
    return s[0] == '-' ? -v : v;
}

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        string dep, oa, dur, ob;
        cin >> dep >> oa >> dur >> ob;
        int local = hm(dep) - offsetOf(oa) + hm(dur) + offsetOf(ob);
        int day = local / 1440, t = local % 1440;
        if (t < 0) { t += 1440; day -= 1; }
        printf("%02d:%02d %c%d\n", t / 60, t % 60, day >= 0 ? '+' : '-', abs(day));
    }
    return 0;
}
