#include <bits/stdc++.h>
using namespace std;

int main() {
    int d, n;
    string w;
    cin >> d >> w >> n;
    vector<string> picked;
    for (int i = 0; i < n; i++) {
        string car;
        cin >> car;
        if (w == "SAT" || w == "SUN") continue;
        if (car[0] == 'E') continue;
        int last = car.back() - '0';
        if (last % 2 != d % 2) picked.push_back(car);
    }
    cout << picked.size() << "\n";
    for (auto& c : picked) cout << c << "\n";
    return 0;
}
