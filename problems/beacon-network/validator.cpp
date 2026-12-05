#include "testlib.h"
#include <numeric>
#include <vector>

struct DSU {
    std::vector<int> p;
    explicit DSU(int n) : p(n + 1) { std::iota(p.begin(), p.end(), 0); }
    int find(int x) { return p[x] == x ? x : (p[x] = find(p[x])); }
    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        p[a] = b;
        return true;
    }
};

int main(int argc, char* argv[]) {
    registerValidation(argc, argv);

    int n = inf.readInt(1, 100000, "n");
    inf.readEoln();

    DSU dsu(n);
    for (int i = 0; i < n - 1; ++i) {
        int u = inf.readInt(1, n, "u");
        inf.readSpace();
        int v = inf.readInt(1, n, "v");
        inf.readSpace();
        inf.readInt(1, 1000000000, "w");
        inf.readEoln();

        ensuref(u != v, "self-loop at vertex %d", u);
        ensuref(dsu.unite(u, v), "cycle detected on edge (%d, %d)", u, v);
    }
    inf.readEof();
    return 0;
}
