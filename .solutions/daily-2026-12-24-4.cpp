#include <bits/stdc++.h>
using namespace std;
struct Chunk { bool digit; string v; };
struct Item { string s; vector<Chunk> c; };
// 숫자 덩어리 비교: 앞자리 0 을 뗀 뒤 길이, 그다음 글자
int cmpNum(const string& a, const string& b) {
    if (a.size() != b.size()) return a.size() < b.size() ? -1 : 1;
    if (a == b) return 0;
    return a < b ? -1 : 1;
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<Item> it(n);
    for (auto& x : it) {
        cin >> x.s;
        const string& s = x.s;
        size_t i = 0;
        while (i < s.size()) {
            size_t j = i;
            bool d = isdigit((unsigned char)s[i]);
            while (j < s.size() && (bool)isdigit((unsigned char)s[j]) == d) j++;
            string part = s.substr(i, j - i);
            if (d) {
                size_t k = 0;
                while (k + 1 < part.size() && part[k] == '0') k++;
                part = part.substr(k);
            } else {
                for (char& ch : part) ch = tolower((unsigned char)ch);
            }
            x.c.push_back({d, part});
            i = j;
        }
    }
    sort(it.begin(), it.end(), [](const Item& a, const Item& b) {
        size_t m = min(a.c.size(), b.c.size());
        for (size_t i = 0; i < m; i++) {
            const Chunk &x = a.c[i], &y = b.c[i];
            if (x.digit != y.digit) return x.digit;  // 숫자 덩어리가 먼저
            int r = x.digit ? cmpNum(x.v, y.v) : x.v.compare(y.v);
            if (r != 0) return r < 0;
        }
        if (a.c.size() != b.c.size()) return a.c.size() < b.c.size();
        return a.s < b.s;
    });
    string out;
    for (auto& x : it) { out += x.s; out += '\n'; }
    cout << out;
}
