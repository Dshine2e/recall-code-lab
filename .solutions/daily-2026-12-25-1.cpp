#include <bits/stdc++.h>
using namespace std;

int grade_of(int v, int t0, int t1, int t2) {
    if (v <= t0) return 0;
    if (v <= t1) return 1;
    if (v <= t2) return 2;
    return 3;
}

int main() {
    int q;
    cin >> q;
    const char* names[] = {"S", "M", "L", "XL"};
    int fee[] = {3000, 4000, 6000, 9000};
    long long total = 0;
    int rejected = 0;
    for (int i = 0; i < q; i++) {
        int a, b, c, w, f;
        cin >> a >> b >> c >> w >> f;
        int s = a + b + c;
        int longest = max(a, max(b, c));
        bool bad = longest > 120 || s > 200 || w > 30;
        int g = 0;
        if (!bad) {
            g = max(grade_of(s, 80, 120, 160), grade_of(w, 2, 5, 15));
            if (f == 1) g++;
            if (g > 3) bad = true;
        }
        if (bad) {
            cout << "REJECT\n";
            rejected++;
        } else {
            cout << names[g] << "\n";
            total += fee[g];
        }
    }
    cout << total << " " << rejected << "\n";
    return 0;
}
