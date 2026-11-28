#include <bits/stdc++.h>
using namespace std;
int main() {
    string s;
    int k;
    cin >> s >> k;
    for (int step = 1; step < k; step++) {
        string t;
        size_t i = 0;
        while (i < s.size()) {
            size_t j = i;
            while (j < s.size() && s[j] == s[i]) j++;
            t += to_string(j - i);
            t += s[i];
            i = j;
        }
        s = t;
    }
    cout << s << "\n";
}
