#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    cin >> s;
    map<string, array<long long, 2>> cnt;
    int side = 0;
    long long coef = 1;
    bool termStart = true;
    size_t i = 0, n = s.size();
    while (i < n) {
        char c = s[i];
        if (c == '+' || c == '=') {
            if (c == '=') side = 1;
            termStart = true;
            i++;
        } else if (isdigit(c)) {
            long long v = 0;
            while (i < n && isdigit(s[i])) v = v * 10 + (s[i++] - '0');
            // 숫자는 항 맨 앞에서만 이 분기로 온다(원소 뒤 숫자는 아래에서 읽음)
            coef = v;
            termStart = false;
        } else {
            if (termStart) { coef = 1; termStart = false; }
            string el(1, c);
            i++;
            if (i < n && islower(s[i])) el += s[i++];
            long long k = 0;
            bool has = false;
            while (i < n && isdigit(s[i])) { k = k * 10 + (s[i++] - '0'); has = true; }
            if (!has) k = 1;
            cnt[el][side] += coef * k;
        }
    }
    bool any = false;
    for (auto &[el, v] : cnt) {
        if (v[0] != v[1]) {
            cout << el << ' ' << v[0] << ' ' << v[1] << '\n';
            any = true;
        }
    }
    if (!any) cout << "BALANCED\n";
    return 0;
}
