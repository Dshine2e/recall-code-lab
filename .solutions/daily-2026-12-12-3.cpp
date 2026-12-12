#include <bits/stdc++.h>
using namespace std;

int main() {
    int s, n;
    cin >> s >> n;
    vector<bool> visited(20000, false);  // 위치는 s + 1 + 2 + ... + n 을 넘지 않음
    int pos = s, right = 0, again = 0, highest = s;
    visited[pos] = true;
    for (int k = 1; k <= n; k++) {
        if (pos - k >= 0 && !visited[pos - k]) {
            pos -= k;
        } else {
            pos += k;
            right++;
            if (visited[pos]) again++;
        }
        visited[pos] = true;
        highest = max(highest, pos);
    }
    cout << pos << "\n" << right << " " << again << "\n" << highest << "\n";
    return 0;
}
