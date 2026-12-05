#include <iostream>
#include <queue>
#include <utility>
#include <vector>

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

    auto farthest = [&](int start) -> std::pair<int, long long> {
        std::vector<long long> dist(n + 1, -1);
        std::queue<int> q;
        dist[start] = 0;
        q.push(start);
        int best_node = start;
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            if (dist[u] > dist[best_node]) best_node = u;
            for (const auto& [v, w] : adj[u]) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + w;
                    q.push(v);
                }
            }
        }
        return {best_node, dist[best_node]};
    };

    auto [s, _] = farthest(1);
    auto [t, diam] = farthest(s);
    std::cout << diam << '\n';
    return 0;
}
