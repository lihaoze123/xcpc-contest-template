#include "testlib.h"
#include <iostream>
#include <string>
#include <vector>

int main(int argc, char* argv[]) {
    registerGen(argc, argv, 1);

    int n = opt<int>("n", 10);
    int max_a = opt<int>("max-a", 100);
    std::string mode = opt<std::string>("mode", "random");
    (void)opt<int>("seed", 0);

    std::vector<int> a(n);
    if (mode == "equal") {
        int val = rnd.next(1, max_a);
        for (int i = 0; i < n; ++i) a[i] = val;
    } else if (mode == "extreme") {
        int min_pos = rnd.next(0, n - 1);
        for (int i = 0; i < n; ++i) a[i] = max_a;
        a[min_pos] = 1;
    } else {
        for (int i = 0; i < n; ++i) a[i] = rnd.next(1, max_a);
    }

    std::cout << n << '\n';
    for (int i = 0; i < n; ++i) {
        if (i) std::cout << ' ';
        std::cout << a[i];
    }
    std::cout << '\n';
    return 0;
}
