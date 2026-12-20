#include <bits/stdc++.h>
using namespace std;

int main() {
    int w;
    string line;
    getline(cin, line);
    w = stoi(line);
    getline(cin, line);
    stringstream ss(line);
    vector<string> rows;
    string word, cur;
    while (ss >> word) {
        if (cur.empty()) cur = word;
        else if ((int)cur.size() + 1 + (int)word.size() <= w) cur += " " + word;
        else {
            rows.push_back(cur);
            cur = word;
        }
    }
    rows.push_back(cur);
    printf("%d\n", (int)rows.size());
    for (auto &r : rows) printf("%s%s\n", r.c_str(), string(w - r.size(), '.').c_str());
    return 0;
}
