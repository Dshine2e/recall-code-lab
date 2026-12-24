#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> price(n + 1, 0), rem(n + 1, 0);
    vector<char> kind(n + 1, 0);
    // 사는 쪽: 가격 높은 순 → (−가격, 번호) 오름차순, 파는 쪽: (가격, 번호) 오름차순
    set<pair<ll, int>> buy, sell;
    ll tq = 0, amt = 0, last = -1;
    int cancels = 0;
    for (int k = 1; k <= n; k++) {
        char t;
        cin >> t;
        if (t == 'C') {
            int j;
            cin >> j;
            if (rem[j] > 0) {
                cancels++;
                if (kind[j] == 'B') buy.erase({-price[j], j});
                else sell.erase({price[j], j});
                rem[j] = 0;
            }
            continue;
        }
        ll p, q;
        cin >> p >> q;
        kind[k] = t;
        price[k] = p;
        auto& other = (t == 'B') ? sell : buy;
        while (q > 0 && !other.empty()) {
            auto it = other.begin();
            int j = it->second;
            ll op = price[j];
            if (t == 'B' ? op > p : op < p) break;
            ll x = min(q, rem[j]);
            q -= x;
            rem[j] -= x;
            tq += x;
            amt += x * op;
            last = op;
            if (rem[j] == 0) other.erase(it);
        }
        if (q > 0) {
            rem[k] = q;
            if (t == 'B') buy.insert({-p, k});
            else sell.insert({p, k});
        }
    }
    ll restQ = 0;
    for (auto& e : buy) restQ += rem[e.second];
    for (auto& e : sell) restQ += rem[e.second];
    cout << tq << " " << amt << " " << last << "\n";
    cout << cancels << "\n";
    cout << (buy.empty() ? -1 : -buy.begin()->first) << " " << (sell.empty() ? -1 : sell.begin()->first) << "\n";
    cout << buy.size() + sell.size() << " " << restQ << "\n";
    return 0;
}
