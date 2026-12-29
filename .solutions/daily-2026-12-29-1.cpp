#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> r(n), c(n), cnt(n, 0);
    for (int i = 0; i < n; i++) cin >> r[i] >> c[i];
    int pairs = 0;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {
            bool hit = r[i] == r[j] || c[i] == c[j] || r[i] - c[i] == r[j] - c[j] || r[i] + c[i] == r[j] + c[j];
            if (hit) { pairs++; cnt[i]++; cnt[j]++; }
        }
    int best = 0;
    for (int i = 1; i < n; i++) if (cnt[i] > cnt[best]) best = i;
    cout << pairs << "\n" << best + 1 << " " << cnt[best] << "\n";
    return 0;
}
