#include <algorithm>
#include <iostream>
#include <vector>

// Deliberate WA: uses 32-bit int for the sum, overflowing on large inputs.
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    std::cin >> n;
    std::vector<int> a(n);
    int mn = 1000000001;
    for (int i = 0; i < n; ++i) {
        std::cin >> a[i];
        mn = std::min(mn, a[i]);
    }
    int ans = 0;
    for (int x : a) ans += (x - mn);
    std::cout << ans << '\n';
    return 0;
}
