#include <algorithm>
#include <iostream>
#include <limits>
#include <vector>

// Deliberate TLE: O(n^2) enumeration of candidate target lengths.
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    std::cin >> n;
    std::vector<long long> a(n);
    for (int i = 0; i < n; ++i) std::cin >> a[i];

    long long best = std::numeric_limits<long long>::max();
    for (int i = 0; i < n; ++i) {
        long long target = a[i];
        bool ok = true;
        long long cost = 0;
        for (int j = 0; j < n; ++j) {
            if (a[j] < target) {
                ok = false;
                break;
            }
            cost += a[j] - target;
        }
        if (ok) best = std::min(best, cost);
    }
    std::cout << best << '\n';
    return 0;
}
