#include <iostream>
#include <vector>

// Alternative valid construction: odd-first for n >= 5, explicit [3, 1, 4, 2] for n = 4.
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    if (!(std::cin >> n)) return 0;

    if (n == 2 || n == 3) {
        std::cout << -1 << '\n';
        return 0;
    }
    if (n == 4) {
        std::cout << "3 1 4 2\n";
        return 0;
    }

    std::vector<int> ans;
    ans.reserve(n);
    for (int i = 1; i <= n; i += 2) ans.push_back(i);
    for (int i = 2; i <= n; i += 2) ans.push_back(i);

    for (int i = 0; i < n; ++i) {
        if (i) std::cout << ' ';
        std::cout << ans[i];
    }
    std::cout << '\n';
    return 0;
}
