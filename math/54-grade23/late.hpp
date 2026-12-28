#include "bridge.hpp"
#include "x23.hpp"
#include "wlate.hpp"
#include "end23.hpp"
#include "extend.hpp"
#include "t22.hpp"
#include "../55-joint21/check_joint21.hpp"
#include "../55-joint21/check_power21.hpp"
#include "../59-mask68/check.hpp"

void check(const Computation& c) {
    check_bridge(c);
    check_symbols23(c);
    check_wlate(c);
    check_first23(c);
    check_extend(c);
    check_t22(c);
    check_joint21(c);
    check_power21(c);
    check_mask68(c);
}
