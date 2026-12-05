#include <algorithm>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>

// Deliberate TLE: O(n^2) all-pairs BFS run against full test suite.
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

    long long ans = 0;
    std::vector<long long> dist(n + 1);
    for (int s = 1; s <= n; ++s) {
        std::fill(dist.begin(), dist.end(), -1);
        std::queue<int> q;
        dist[s] = 0;
        q.push(s);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            ans = std::max(ans, dist[u]);
            for (const auto& [v, w] : adj[u]) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + w;
                    q.push(v);
                }
            }
        }
    }
    std::cout << ans << '\n';
    return 0;
}
