#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<array<long long, 4>> r(n);
    vector<long long> xs, ys;
    for (auto& q : r) {
        scanf("%lld %lld %lld %lld", &q[0], &q[1], &q[2], &q[3]);
        xs.push_back(q[0]); xs.push_back(q[2]);
        ys.push_back(q[1]); ys.push_back(q[3]);
    }
    sort(xs.begin(), xs.end()); xs.erase(unique(xs.begin(), xs.end()), xs.end());
    sort(ys.begin(), ys.end()); ys.erase(unique(ys.begin(), ys.end()), ys.end());
    int W = xs.size() - 1, H = ys.size() - 1;
    vector<vector<char>> cov(W, vector<char>(H, 0));
    auto id = [](const vector<long long>& v, long long x) {
        return int(lower_bound(v.begin(), v.end(), x) - v.begin());
    };
    for (auto& q : r) {
        int a = id(xs, q[0]), b = id(xs, q[2]), c = id(ys, q[1]), d = id(ys, q[3]);
        for (int i = a; i < b; i++)
            for (int j = c; j < d; j++) cov[i][j] = 1;
    }
    long long area = 0;
    for (int i = 0; i < W; i++)
        for (int j = 0; j < H; j++)
            if (cov[i][j]) area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j]);
    printf("%lld\n", area);
}
