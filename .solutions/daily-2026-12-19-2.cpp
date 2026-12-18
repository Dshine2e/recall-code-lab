#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    int bestSteps = -1;
    long long bestStart = 0;
    for (int i = 0; i < n; i++) {
        long long a;
        cin >> a;
        long long x = a, peak = a;
        int steps = 0;
        while (x != 1) {
            if (x % 2 == 0) x /= 2;
            else x = 3 * x + 1;
            steps++;
            peak = max(peak, x);
        }
        cout << steps << ' ' << peak << '\n';
        if (steps > bestSteps) {
            bestSteps = steps;
            bestStart = a;
        }
    }
    cout << bestStart << '\n';
}
