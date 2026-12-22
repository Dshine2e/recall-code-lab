#include <bits/stdc++.h>
using namespace std;

string fmt(int t) {
    int day = t / 1440, rest = t % 1440;
    char buf[32];
    snprintf(buf, sizeof buf, "%02d:%02d", rest / 60, rest % 60);
    string s = buf;
    if (day > 0) s += "+" + to_string(day);
    return s;
}

int main() {
    string hm;
    int n, b, k, g;
    cin >> hm >> n >> b >> k >> g;
    int start = stoi(hm.substr(0, 2)) * 60 + stoi(hm.substr(3, 2));
    int t = start;
    for (int i = 1; i <= n; i++) {
        int len;
        cin >> len;
        int end = t + len;
        cout << i << " " << fmt(t) << "-" << fmt(end) << "\n";
        t = end;
        if (i < n) t += (i == k ? g : b);
    }
    int total = t - start;
    cout << "TOTAL " << total / 60 << " " << total % 60 << "\n";
    return 0;
}
