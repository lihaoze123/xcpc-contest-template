#include <algorithm>
#include <iostream>
#include <utility>
#include <vector>

// Iterative tree DP for diameter (stack-safe on n = 1e5 chains).
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    if (!(std::cin >> n)) return 0;

    std::vector<std::vector<std::pair<int, int>>> adj(n + 1);
    for (int i = 0; i < n - 1; ++i) {
        int u, v, w;
        std::cin >> u >> v >> w;
        adj[u].push_back({v, w});
        adj[v].push_back({u, w});
    }

    std::vector<int> parent(n + 1, 0);
    std::vector<int> order;
    order.reserve(n);
    order.push_back(1);
    for (int i = 0; i < static_cast<int>(order.size()); ++i) {
        int u = order[i];
        for (const auto& [v, w] : adj[u]) {
            if (v == parent[u]) continue;
            parent[v] = u;
            order.push_back(v);
        }
    }

    std::vector<long long> best1(n + 1, 0), best2(n + 1, 0);
    long long ans = 0;
    for (int i = n - 1; i >= 0; --i) {
        int u = order[i];
        for (const auto& [v, w] : adj[u]) {
            if (v == parent[u]) continue;
            long long cand = best1[v] + w;
            if (cand > best1[u]) {
                best2[u] = best1[u];
                best1[u] = cand;
            } else if (cand > best2[u]) {
                best2[u] = cand;
            }
        }
        ans = std::max(ans, best1[u] + best2[u]);
    }

    std::cout << ans << '\n';
    return 0;
}
