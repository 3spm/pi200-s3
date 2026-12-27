#include "bridge.hpp"
#include "nu6.hpp"
#include "universal.hpp"
#include "v12.hpp"
#include "nu8.hpp"
#include "nu32.hpp"
#include "wearly.hpp"

void check(const Computation& c) {
    check_bridge(c);
    check_universal23(c);
    check_v12(c);
    check_nu8(c);
    check_nu32(c);
    check_nu6(c);
    check_wearly(c);
}
