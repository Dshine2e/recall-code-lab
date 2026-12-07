#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long cap;
    cin >> n >> cap;
    vector<long long> sz(n);
    vector<int> left(n), last(n, 0);
    for (int i = 0; i < n; i++) cin >> sz[i] >> left[i];
    queue<int> q;
    for (int i = 0; i < n; i++) q.push(i);
    int runs = 0;
    vector<int> boarded;
    while (!q.empty()) {
        runs++;
        long long total = 0;
        boarded.clear();
        while (!q.empty() && total + sz[q.front()] <= cap) {
            int g = q.front();
            q.pop();
            total += sz[g];
            boarded.push_back(g);
        }
        for (int g : boarded) {
            if (--left[g] > 0) q.push(g);
            else last[g] = runs;
        }
    }
    cout << runs << '\n';
    for (int i = 0; i < n; i++) cout << last[i] << (i + 1 < n ? ' ' : '\n');
    return 0;
}
