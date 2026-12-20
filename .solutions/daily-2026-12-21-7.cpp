#include <bits/stdc++.h>
using namespace std;

vector<int> masks, lens;
int best = -1;
long long ways = 0;

void go(int i, int used, int total) {
    if (i == (int)masks.size()) {
        if (total > best) best = total, ways = 1;
        else if (total == best) ways++;
        return;
    }
    if (!(used & masks[i])) go(i + 1, used | masks[i], total + lens[i]);
    go(i + 1, used, total);
}

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        string s;
        cin >> s;
        int m = 0;
        bool ok = true;
        for (char ch : s) {
            int b = 1 << (ch - 'a');
            if (m & b) { ok = false; break; }
            m |= b;
        }
        if (ok) masks.push_back(m), lens.push_back(s.size());
    }
    go(0, 0, 0);
    printf("%d %lld\n", best, ways);
    return 0;
}
