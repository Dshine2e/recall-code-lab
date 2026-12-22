#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> price(n + 1), stock(n + 1);
    for (int i = 1; i <= n; i++) cin >> price[i] >> stock[i];
    int money = 0, total = 0;
    for (int q = 0; q < m; q++) {
        string cmd;
        cin >> cmd;
        if (cmd == "COIN") {
            int x;
            cin >> x;
            if (money + x > 5000) cout << "REJECT " << x << "\n";
            else money += x;
        } else if (cmd == "PUSH") {
            int k;
            cin >> k;
            if (stock[k] == 0) cout << "SOLD OUT\n";
            else if (money < price[k]) cout << "NEED " << price[k] - money << "\n";
            else {
                money -= price[k];
                stock[k]--;
                total += price[k];
                cout << "OK " << money << "\n";
            }
        } else {
            cout << "RETURN " << money << "\n";
            money = 0;
        }
    }
    cout << "TOTAL " << total << " " << money << "\n";
    return 0;
}
