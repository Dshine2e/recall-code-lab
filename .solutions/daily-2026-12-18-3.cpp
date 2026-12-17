#include <bits/stdc++.h>
using namespace std;

const string DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";

long long toDec(const string& s, int b) {
    long long v = 0;
    for (char c : s) v = v * b + (long long)DIG.find(c);
    return v;
}

string toBase(long long v, int b) {
    if (v == 0) return "0";
    string r;
    while (v > 0) {
        r += DIG[v % b];
        v /= b;
    }
    reverse(r.begin(), r.end());
    return r;
}

int main() {
    int b;
    string s, t;
    cin >> b >> s >> t;
    long long x = toDec(s, b), y = toDec(t, b);
    cout << x << "\n" << y << "\n" << x + y << "\n" << toBase(x + y, b) << "\n";
    return 0;
}
