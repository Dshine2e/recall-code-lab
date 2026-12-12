#include <bits/stdc++.h>
using namespace std;

int n;
vector<long long> mx;  // 남은 칸은 최대 1e9 + 2e5 * 1e9 라 long long

void build(int node, int lo, int hi, const vector<long long> &c) {
    if (lo == hi) { mx[node] = c[lo]; return; }
    int mid = (lo + hi) / 2;
    build(2 * node, lo, mid, c);
    build(2 * node + 1, mid + 1, hi, c);
    mx[node] = max(mx[2 * node], mx[2 * node + 1]);
}

void add(int node, int lo, int hi, int pos, long long v) {
    if (lo == hi) { mx[node] += v; return; }
    int mid = (lo + hi) / 2;
    if (pos <= mid) add(2 * node, lo, mid, pos, v);
    else add(2 * node + 1, mid + 1, hi, pos, v);
    mx[node] = max(mx[2 * node], mx[2 * node + 1]);
}

// [l, n] 에서 값이 x 이상인 가장 왼쪽 위치, 없으면 -1
int findFirst(int node, int lo, int hi, int l, long long x) {
    if (hi < l || mx[node] < x) return -1;
    if (lo == hi) return lo;
    int mid = (lo + hi) / 2;
    int r = findFirst(2 * node, lo, mid, l, x);
    if (r != -1) return r;
    return findFirst(2 * node + 1, mid + 1, hi, l, x);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> n >> q;
    vector<long long> c(n + 1);
    for (int i = 1; i <= n; i++) cin >> c[i];
    mx.assign(4 * n + 4, 0);
    build(1, 1, n, c);
    string out;
    while (q--) {
        int t;
        cin >> t;
        if (t == 1) {
            int l;
            long long x;
            cin >> l >> x;
            int j = findFirst(1, 1, n, l, x);
            if (j != -1) add(1, 1, n, j, -x);
            out += to_string(j);
            out += '\n';
        } else {
            int i;
            long long y;
            cin >> i >> y;
            add(1, 1, n, i, y);
        }
    }
    cout << out;
    return 0;
}
