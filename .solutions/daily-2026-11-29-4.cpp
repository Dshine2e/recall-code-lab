#include <bits/stdc++.h>
using namespace std;
struct Chunk { bool dig; string s; };
// returns <0, 0, >0
int cmpChunk(const Chunk& a, const Chunk& b) {
    if (a.dig != b.dig) return a.dig ? -1 : 1;
    if (a.dig) {
        if (a.s.size() != b.s.size()) return a.s.size() < b.s.size() ? -1 : 1;
    }
    return a.s.compare(b.s);
}
int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<string> name(n);
    vector<vector<Chunk>> ch(n);
    char buf[64];
    for (int i = 0; i < n; i++) {
        if (scanf("%s", buf) != 1) return 0;
        name[i] = buf;
        const string& s = name[i];
        size_t p = 0;
        while (p < s.size()) {
            bool d = isdigit((unsigned char)s[p]);
            size_t q = p;
            while (q < s.size() && (bool)isdigit((unsigned char)s[q]) == d) q++;
            string c = s.substr(p, q - p);
            if (d) {
                size_t z = c.find_first_not_of('0');
                c = (z == string::npos) ? "" : c.substr(z);
            }
            ch[i].push_back({d, c});
            p = q;
        }
    }
    vector<int> idx(n);
    iota(idx.begin(), idx.end(), 0);
    sort(idx.begin(), idx.end(), [&](int x, int y) {
        const auto& a = ch[x];
        const auto& b = ch[y];
        size_t m = min(a.size(), b.size());
        for (size_t k = 0; k < m; k++) {
            int c = cmpChunk(a[k], b[k]);
            if (c != 0) return c < 0;
        }
        if (a.size() != b.size()) return a.size() < b.size();
        return name[x] < name[y];
    });
    string out;
    for (int i : idx) { out += name[i]; out += '\n'; }
    fwrite(out.data(), 1, out.size(), stdout);
}
