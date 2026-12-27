#include "ranks.hpp"
#include "../51-tail/ordinary.hpp"
void check(const Computation& c) {
    targets::high(c);
    check_crossings(c);
}
