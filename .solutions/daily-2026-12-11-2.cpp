#include <bits/stdc++.h>
using namespace std;

int main() {
    string line;
    getline(cin, line);
    stringstream ss(line);
    vector<string> w;
    string t;
    while (ss >> t) w.push_back(t);
    set<string> small = {"a", "an", "the", "and", "or", "of", "in", "on", "at", "to"};
    int n = w.size();
    for (int i = 0; i < n; i++) {
        string s = w[i];
        for (char &c : s) c = tolower((unsigned char)c);
        bool keep = (i > 0 && i < n - 1 && small.count(s));
        if (!keep) s[0] = toupper((unsigned char)s[0]);
        if (i) cout << ' ';
        cout << s;
    }
    cout << '\n';
    return 0;
}
