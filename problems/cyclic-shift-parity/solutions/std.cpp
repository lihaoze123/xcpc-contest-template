#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    if (!(std::cin >> n)) return 0;

    if (n == 2 || n == 3) {
        std::cout << -1 << '\n';
        return 0;
    }

    std::vector<int> ans;
    ans.reserve(n);
    for (int i = 2; i <= n; i += 2) ans.push_back(i);
    for (int i = 1; i <= n; i += 2) ans.push_back(i);

    for (int i = 0; i < n; ++i) {
        if (i) std::cout << ' ';
        std::cout << ans[i];
    }
    std::cout << '\n';
    return 0;
}
