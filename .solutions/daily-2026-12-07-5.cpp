#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    priority_queue<pair<long long, long long>, vector<pair<long long, long long>>, greater<>> pq;
    unordered_map<long long, long long> price;
    price.reserve(1 << 19);
    string out;
    while (q--) {
        int t;
        cin >> t;
        if (t == 1) {
            long long x, p;
            cin >> x >> p;
            price[x] = p;
            pq.push({p, x});
        } else if (t == 2) {
            long long x;
            cin >> x;
            price.erase(x);
        } else {
            while (!pq.empty()) {
                auto [p, x] = pq.top();
                auto it = price.find(x);
                if (it != price.end() && it->second == p) break;
                pq.pop();
            }
            if (pq.empty()) { out += "EMPTY\n"; continue; }
            auto [p, x] = pq.top();
            out += to_string(x) + " " + to_string(p) + "\n";
            if (t == 4) { pq.pop(); price.erase(x); }
        }
    }
    cout << out;
    return 0;
}
