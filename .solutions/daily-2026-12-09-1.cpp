#include <bits/stdc++.h>
using namespace std;

int main() {
    string target, record;
    cin >> target >> record;
    string typed;
    int wasted = 0;
    for (char c : record) {
        if (c == '<') {
            if (typed.empty()) wasted++;
            else typed.pop_back();
        } else {
            typed.push_back(c);
        }
    }
    int n = typed.size(), m = target.size();
    int wrong = 0;
    for (int i = 0; i < max(n, m); i++) {
        if (i >= n || i >= m || typed[i] != target[i]) wrong++;
    }
    cout << (typed.empty() ? string("EMPTY") : typed) << "\n" << wasted << "\n" << wrong << "\n";
    return 0;
}
