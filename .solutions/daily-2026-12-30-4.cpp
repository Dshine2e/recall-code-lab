#include <bits/stdc++.h>
using namespace std;

struct Parcel {
    long long inv;
    int urgent, zone;
    long long addr;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<Parcel> v(n);
    for (auto &p : v) cin >> p.inv >> p.urgent >> p.zone >> p.addr;
    sort(v.begin(), v.end(), [](const Parcel &x, const Parcel &y) {
        if (x.urgent != y.urgent) return x.urgent > y.urgent;
        if (x.zone != y.zone) return x.zone < y.zone;
        if (x.addr != y.addr) {
            if (x.zone % 2 == 1) return x.addr < y.addr;
            return x.addr > y.addr;
        }
        return x.inv < y.inv;
    });
    string out;
    for (auto &p : v) {
        out += to_string(p.inv);
        out += '\n';
    }
    cout << out;
    return 0;
}
