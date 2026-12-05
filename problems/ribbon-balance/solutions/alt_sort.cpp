#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    std::cin >> n;
    std::vector<long long> a(n);
    for (int i = 0; i < n; ++i) std::cin >> a[i];
    std::sort(a.begin(), a.end());

    long long ans = 0;
    for (int i = 1; i < n; ++i) ans += a[i] - a[0];
    std::cout << ans << '\n';
    return 0;
}
