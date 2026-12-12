#include <bits/stdc++.h>
using namespace std;

int D;

long long nextValue(long long x) {
    string s = to_string(x);
    while ((int)s.size() < D) s = "0" + s;
    string a = s, b = s;
    sort(a.begin(), a.end());              // 작은 순
    sort(b.begin(), b.end(), greater<char>());  // 큰 순
    return stoll(b) - stoll(a);
}

int main() {
    string xs;
    cin >> D >> xs;
    long long x = stoll(xs);
    vector<long long> seq = {x};
    while (true) {
        x = nextValue(x);
        auto it = find(seq.begin(), seq.end(), x);
        if (it != seq.end()) {
            int start = it - seq.begin();
            int k = seq.size();
            cout << k << "\n" << k - start << "\n";
            for (int i = start; i < k; i++) {
                if (i > start) cout << ' ';
                cout << setw(D) << setfill('0') << seq[i];
            }
            cout << "\n";
            break;
        }
        seq.push_back(x);
    }
    return 0;
}
