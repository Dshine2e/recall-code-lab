#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int r, c, q;
    cin >> r >> c >> q;
    vector<int> grid((size_t)r * c, 0), pos((size_t)r * c + 1);
    // 바깥 층부터 한 바퀴씩 채운다
    int top = 0, bottom = r - 1, left = 0, right = c - 1, k = 1;
    while (top <= bottom && left <= right) {
        for (int j = left; j <= right; j++) grid[top * c + j] = k++;
        for (int i = top + 1; i <= bottom; i++) grid[i * c + right] = k++;
        if (top < bottom)
            for (int j = right - 1; j >= left; j--) grid[bottom * c + j] = k++;
        if (left < right)
            for (int i = bottom - 1; i > top; i--) grid[i * c + left] = k++;
        top++; bottom--; left++; right--;
    }
    for (int i = 0; i < r * c; i++) pos[grid[i]] = i;
    string out;
    while (q--) {
        int t;
        cin >> t;
        if (t == 1) {
            int v;
            cin >> v;
            out += to_string(pos[v] / c + 1) + ' ' + to_string(pos[v] % c + 1) + '\n';
        } else {
            int y, x;
            cin >> y >> x;
            out += to_string(grid[(y - 1) * c + (x - 1)]) + '\n';
        }
    }
    cout << out;
}
