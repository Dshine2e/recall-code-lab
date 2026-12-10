#include <bits/stdc++.h>
using namespace std;
int main() {
    string r;
    cin >> r;
    int a = 0, b = 0, ignored = 0, holdA = 0, holdB = 0;
    char winner = 0;
    for (int k = 0; k < (int)r.size(); k++) {
        if (winner) { ignored++; continue; }
        int total = a + b;  // 지금까지 끝난 랠리 수
        char server;
        if (total < 20) server = ((total / 2) % 2 == 0) ? 'A' : 'B';
        else server = (total % 2 == 0) ? 'A' : 'B';
        char c = r[k];
        if (c == server) { if (c == 'A') holdA++; else holdB++; }
        if (c == 'A') a++; else b++;
        if ((a >= 11 || b >= 11) && abs(a - b) >= 2) winner = a > b ? 'A' : 'B';
    }
    cout << a << ' ' << b << '\n';
    if (winner) cout << winner << '\n'; else cout << "NONE\n";
    cout << ignored << '\n' << holdA << ' ' << holdB << '\n';
}
