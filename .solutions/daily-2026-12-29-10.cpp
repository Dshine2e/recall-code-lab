#include <bits/stdc++.h>
using namespace std;

int sz;
vector<int> bit;

void add(int i, int v) {
    for (; i <= sz; i += i & -i) bit[i] += v;
}

int prefix(int i) {
    int s = 0;
    for (; i > 0; i -= i & -i) s += bit[i];
    return s;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    sz = n + q;
    bit.assign(sz + 1, 0);
    vector<int> pos(n + 1);
    for (int i = 1; i <= n; i++) { pos[i] = q + i; add(q + i, 1); }
    int front = q;
    long long total = 0;
    string out;
    while (q--) {
        int t, x;
        cin >> t >> x;
        if (t == 1) {
            total += prefix(pos[x]) - 1;
            add(pos[x], -1);
            pos[x] = front--;
            add(pos[x], 1);
        } else {
            out += to_string(prefix(pos[x]));
            out += '\n';
        }
    }
    out += to_string(total);
    out += '\n';
    cout << out;
    return 0;
}
