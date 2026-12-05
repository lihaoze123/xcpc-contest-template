#include <iostream>

// Deliberate WA: ignores impossible cases and outputs 1..n directly.
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    if (!(std::cin >> n)) return 0;

    for (int i = 1; i <= n; ++i) {
        if (i > 1) std::cout << ' ';
        std::cout << i;
    }
    std::cout << '\n';
    return 0;
}
