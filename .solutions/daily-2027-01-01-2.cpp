#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k, t;
    cin >> n >> k >> t;
    vector<int> fin;
    int dnf = 0, err = 0, over = 0;
    for (int r = 0; r < n; r++) {
        int bib;
        cin >> bib;
        vector<int> a(k);
        for (auto &x : a) cin >> x;
        bool missing = false, bad = false;
        for (int i = 0; i < k; i++) if (a[i] == -1) missing = true;
        for (int i = 0; i + 1 < k; i++) if (a[i] >= a[i + 1]) bad = true;
        if (missing) dnf++;
        else if (bad) err++;
        else if (a[k - 1] > t) over++;
        else fin.push_back(bib);
    }
    if (fin.empty()) cout << "NONE\n";
    else {
        for (size_t i = 0; i < fin.size(); i++) cout << fin[i] << (i + 1 < fin.size() ? " " : "\n");
    }
    cout << "DNF " << dnf << " ERROR " << err << " OVER " << over << "\n";
    return 0;
}
