#include <algorithm>
#include <iostream>
#include <limits>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    if (!(std::cin >> n)) return 0;

    long long sum = 0;
    long long mn = std::numeric_limits<long long>::max();
    for (int i = 0; i < n; ++i) {
        long long x;
        std::cin >> x;
        sum += x;
        mn = std::min(mn, x);
    }
    std::cout << (sum - mn * n) << '\n';
    return 0;
}
