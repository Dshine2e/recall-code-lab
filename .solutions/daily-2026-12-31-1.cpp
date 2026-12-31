#include <bits/stdc++.h>
using namespace std;

int main() {
    int alone, guard, mx, n;
    cin >> alone >> guard >> mx >> n;
    int ok = 0;
    for (int i = 0; i < n; i++) {
        string name, g, s;
        int h, age;
        cin >> name >> h >> age >> g >> s;
        string res;
        if (s == "Y") res = "REJECT-HEALTH";
        else if (h > mx) res = "REJECT-TALL";
        else if (h < guard) res = "REJECT-SHORT";
        else if (h < alone || age < 7) res = (g == "Y") ? "OK-WITH-GUARDIAN" : "REJECT-NEED-GUARDIAN";
        else res = "OK";
        if (res[0] == 'O') ok++;
        cout << name << ' ' << res << '\n';
    }
    cout << ok << '\n';
    return 0;
}
