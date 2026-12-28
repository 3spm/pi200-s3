#include "../49-targets/ranks.hpp"
void check(const Computation& c) {
    // A raw Y19 cycle through 23 cannot lie in <1,2,4> unless it is zero.
    targets::bound(c,199,19,5,7,2,{{{21,4}},{{22,2}},{{23,4},{23,8}}});
}
