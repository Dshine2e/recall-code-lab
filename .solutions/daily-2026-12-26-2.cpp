#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, d;
    cin >> n >> d;
    vector<int> kept;
    int broken = 0, spike = 0;
    bool has = false;
    int last = 0;
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        if (x == -1) broken++;
        else if (has && abs(x - last) > d) spike++;
        else { kept.push_back(x); last = x; has = true; }
    }
    cout << kept.size() << "\n";
    if (kept.empty()) cout << "EMPTY\n";
    else {
        for (size_t i = 0; i < kept.size(); i++) cout << (i ? " " : "") << kept[i];
        cout << "\n";
    }
    cout << broken << " " << spike << "\n";
}
