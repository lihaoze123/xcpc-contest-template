#include "testlib.h"
#include <iostream>

int main(int argc, char* argv[]) {
    registerGen(argc, argv, 1);
    int min_n = opt<int>("min-n", 4);
    int max_n = opt<int>("max-n", 100);
    (void)opt<int>("seed", 0);
    std::cout << rnd.next(min_n, max_n) << '\n';
    return 0;
}
