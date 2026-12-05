#include "testlib.h"
#include <cstdlib>
#include <vector>

bool checkOutput(InStream& stream, int n, TResult failResult) {
    if (n == 2 || n == 3) {
        int v = stream.readInt(-1, n, "ans");
        if (v != -1) {
            stream.quitf(failResult, "expected -1 for n = %d, got %d", n, v);
        }
        return true;
    }

    std::vector<int> p(n);
    std::vector<int> seen(n + 1, 0);
    for (int i = 0; i < n; ++i) {
        p[i] = stream.readInt(1, n, "p[i]");
        if (seen[p[i]]) {
            stream.quitf(failResult, "duplicate value %d in permutation", p[i]);
        }
        seen[p[i]] = 1;
    }
    for (int i = 0; i + 1 < n; ++i) {
        if (std::abs(p[i] - p[i + 1]) < 2) {
            stream.quitf(
                failResult,
                "adjacent elements p[%d]=%d and p[%d]=%d differ by less than 2",
                i + 1, p[i], i + 2, p[i + 1]
            );
        }
    }
    return true;
}

int main(int argc, char* argv[]) {
    registerTestlibCmd(argc, argv);
    int n = inf.readInt(1, 100000, "n");

    checkOutput(ans, n, _fail);
    checkOutput(ouf, n, _wa);

    quitf(_ok, "valid permutation for n = %d", n);
}
