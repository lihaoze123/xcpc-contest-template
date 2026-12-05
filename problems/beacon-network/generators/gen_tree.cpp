#include "testlib.h"
#include <iostream>
#include <numeric>
#include <string>
#include <tuple>
#include <vector>

int main(int argc, char* argv[]) {
    registerGen(argc, argv, 1);

    int n = opt<int>("n", 10);
    int max_w = opt<int>("max-w", 100);
    std::string mode = opt<std::string>("mode", "random");
    (void)opt<int>("seed", 0);

    std::vector<int> perm(n);
    std::iota(perm.begin(), perm.end(), 1);
    shuffle(perm.begin(), perm.end());

    std::vector<std::tuple<int, int, int>> edges;
    edges.reserve(n > 0 ? n - 1 : 0);

    for (int i = 1; i < n; ++i) {
        int parent = 0;
        if (mode == "chain") {
            parent = i - 1;
        } else if (mode == "star") {
            parent = 0;
        } else if (mode == "broom") {
            int stem = n / 2;
            parent = (i < stem) ? (i - 1) : (stem - 1);
        } else {
            parent = rnd.next(0, i - 1);
        }
        int u = perm[parent];
        int v = perm[i];
        if (rnd.next(0, 1)) std::swap(u, v);
        int w = rnd.next(1, max_w);
        edges.emplace_back(u, v, w);
    }

    shuffle(edges.begin(), edges.end());

    std::cout << n << '\n';
    for (const auto& [u, v, w] : edges) {
        std::cout << u << ' ' << v << ' ' << w << '\n';
    }
    return 0;
}
