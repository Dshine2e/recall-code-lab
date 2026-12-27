#include <bits/stdc++.h>
using namespace std;

int main() {
    int k, h, m;
    cin >> k >> h >> m;
    vector<int> hs(k + 1);
    for (int i = 1; i <= k; i++) cin >> hs[i];
    int fail = 0, firstFull = 0;
    for (int i = 1; i <= m; i++) {
        int a, b;
        cin >> a >> b;
        if (hs[a] == 0 || hs[b] == h) { fail++; continue; }
        hs[a]--;
        hs[b]++;
        if (hs[b] == h && firstFull == 0) firstFull = i;
    }
    cout << fail << "\n";
    for (int i = 1; i <= k; i++) cout << hs[i] << (i == k ? "\n" : " ");
    cout << firstFull << "\n";
    return 0;
}
