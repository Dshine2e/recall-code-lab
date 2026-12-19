#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, c, s;
    cin >> n >> c >> s;
    vector<int> passed;
    int cut = 0;
    for (int i = 1; i <= n; i++) {
        int a, b, d;
        cin >> a >> b >> d;
        bool low = (a < c) || (b < c) || (d < c);
        if (low) cut++;
        else if (a + b + d >= s) passed.push_back(i);
    }
    cout << passed.size() << "\n";
    if (passed.empty()) cout << "NONE\n";
    else {
        for (size_t k = 0; k < passed.size(); k++) cout << (k ? " " : "") << passed[k];
        cout << "\n";
    }
    cout << cut << "\n";
    return 0;
}
