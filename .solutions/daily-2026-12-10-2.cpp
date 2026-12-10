#include <bits/stdc++.h>
using namespace std;
bool leap(int y) { return y % 400 == 0 || (y % 4 == 0 && y % 100 != 0); }
int mdays(int y, int m) {
    static const int L[12] = {31,28,31,30,31,30,31,31,30,31,30,31};
    return (m == 2 && leap(y)) ? 29 : L[m - 1];
}
int main() {
    const string names[7] = {"MON","TUE","WED","THU","FRI","SAT","SUN"};
    string t1, w, t2;
    cin >> t1 >> w >> t2;
    int y = stoi(t1.substr(0,4)), m = stoi(t1.substr(5,2)), d = stoi(t1.substr(8,2));
    int Y = stoi(t2.substr(0,4)), M = stoi(t2.substr(5,2)), D = stoi(t2.substr(8,2));
    int wi = find(names, names + 7, w) - names;
    int diff = 0, weekend = 0;
    // 하루씩 넘기기
    while (!(y == Y && m == M && d == D)) {
        d++;
        if (d > mdays(y, m)) { d = 1; m++; if (m > 12) { m = 1; y++; } }
        diff++;
        wi = (wi + 1) % 7;
        if (!(y == Y && m == M && d == D) && wi >= 5) weekend++;
    }
    if (diff == 0) cout << "D-DAY\n"; else cout << "D-" << diff << "\n";
    cout << names[wi] << "\n" << weekend << "\n";
}
