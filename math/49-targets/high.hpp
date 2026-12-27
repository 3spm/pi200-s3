#include "ranks.hpp"
#include "../51-tail/ordinary.hpp"
#include "../52-high/ordinary.hpp"
void check(const Computation& c) {
    targets::high(c);
    check_crossings(c);
    check52(c);
}
