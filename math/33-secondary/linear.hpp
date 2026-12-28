// F2 elimination and the Boolean coefficient ring used by test.cpp.
#pragma once
#ifdef NDEBUG
#error Assertions must be enabled
#endif
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <iterator>
#include <map>
#include <tuple>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

using namespace std;
using Id = uint32_t;
using Wide = uint64_t;
using Row = vector<Id>;
using Rows = vector<Row>;
constexpr Id cutoff = 1u << 23;
constexpr Id capacity = 1u << 28;

template<class F>
void bits(Id mask, F emit) {
    while (mask) {
        emit(countr_zero(mask));
        mask &= mask-1;
    }
}

// A sorted list with duplicates removed in pairs represents a binary row.
void normalize(Row& r) {
    sort(r.begin(), r.end());
    size_t j = 0;
    for (Id x : r) {
        if (j && r[j-1] == x) --j;
        else r[j++] = x;
    }
    r.resize(j);
}

void plus_in(Row& a, const Row& b) {
    if (b.empty()) return;
    if (a.empty()) { a = b; return; }
    Row c;
    c.reserve(a.size()+b.size());
    set_symmetric_difference(a.begin(),a.end(),b.begin(),b.end(),back_inserter(c));
    a.swap(c);
}

// Each higher bit set marks a nonempty word at the level below it.
class Work {
    array<vector<Wide>,5> level;
public:
    Work() {
        Id size = capacity;
        for (auto& a : level) {
            size = (size+63)/64;
            a.resize(size);
        }
        assert(size == 1);
    }
    bool empty() const { return !level.back()[0]; }
    void toggle(Id i) {
        assert(i < capacity);
        for (auto& a : level) {
            auto& word = a[i/64];
            Wide old = word;
            word ^= Wide(1) << (i%64);
            if (old && word) break;
            i /= 64;
        }
    }
    Id largest() const {
        Id i = 0;
        for (size_t k=level.size(); k--;) {
            Wide w = level[k][i];
            assert(w);
            i = 64*i + (63-countl_zero(w));
        }
        return i;
    }
    Row drain() {
        Row r;
        while (!empty()) {
            Id i = largest();
            r.push_back(i);
            toggle(i);
        }
        reverse(r.begin(), r.end());
        return r;
    }
} work;

// Pivot by greatest label. A row containing the constant alone would be a
// contradiction. Labels at or above cutoff are local unknowns of one stage.
struct System {
    unordered_map<Id, Row> pivots;
    bool add(const Row& r) {
        assert(work.empty());
        for (Id i : r) work.toggle(i);
        while (!work.empty()) {
            Id k = work.largest();
            assert(k);
            auto it = pivots.find(k);
            if (it == pivots.end()) {
                pivots.emplace(k,work.drain());
                return true;
            }
            for (Id i : it->second) work.toggle(i);
        }
        return false;
    }
    Row reduce(const Row& r) const {
        assert(work.empty());
        for (Id i : r) work.toggle(i);
        Row out;
        while (!work.empty()) {
            Id k = work.largest();
            auto it = pivots.find(k);
            if (it == pivots.end()) {
                out.push_back(k);
                work.toggle(k);
            } else {
                for (Id i : it->second) work.toggle(i);
            }
        }
        reverse(out.begin(),out.end());
        return out;
    }
    void flatten() {
        Row order;
        for (auto& [i,r] : pivots) order.push_back(i);
        sort(order.begin(),order.end());
        for (Id i : order) {
            auto& r = pivots.at(i);
            assert(r.back() == i);
            r.pop_back();
            r = reduce(r);
            r.push_back(i);
        }
    }
    void forget_local() {
        for (auto p=pivots.begin(); p!=pivots.end();) {
            if (p->first >= cutoff) p = pivots.erase(p);
            else ++p;
        }
    }
};

// Boolean monomials are sets of variables. A row of monomial IDs is their
// sum. ID 0 denotes 1. Rows for intermediate products can be large, so we
// may omit an entire signed relation if its expansion exceeds the limit.
struct Omit {};

class Ring {
    Rows factors = {{}};
    unordered_map<Wide,Id> variables;
    unordered_map<Wide,Id> products;
    Id times(Id a, Id b) {
        if (a == b || b == 0) return a;
        if (a == 0) return b;
        assert(a < factors.size() && b < factors.size());
        const Row& x = factors[a];
        const Row& y = factors[b];
        Row z;
        z.reserve(x.size()+y.size());
        set_union(x.begin(),x.end(),y.begin(),y.end(),back_inserter(z));
        if (z == x) return a;
        if (z == y) return b;
        // Verify the entire factor list, including on hash collisions.
        Wide h = 0;
        for (Id i : z) h = (h ^ i) * 0x100000001b3ULL;
        while (products.count(h)) {
            Id k = products.at(h);
            if (factors[k] == z) return k;
            ++h;
        }
        Id id = factors.size();
        assert(id < cutoff);
        products[h] = id;
        factors.push_back(std::move(z));
        return id;
    }
public:
    const Rows& monomials() const { return factors; }
    Id variable(Id tag, Id index) {
        if (index == 0) return 0;
        Wide key = (Wide(tag)<<32) | index;
        auto [it,fresh] = variables.emplace(key,factors.size());
        if (fresh) {
            assert(it->second < cutoff);
            factors.push_back({it->second});
        }
        return it->second;
    }
#ifdef PI200_EXTENDED
    // A new symbol may stand for a long sum. Equal sums share a symbol,
    // with equality checked on the entire row. Leaving the definition
    // out of the linear system can only discard consequences.
    map<Row, Id> aliases;
    size_t product_limit = 500;
    Id abbreviation(const Row& r) {
        assert(!r.empty());
        if (r.size()==1) return r.front();
        auto [it, fresh]=aliases.emplace(r, 0);
        if (fresh) it->second=variable(777, aliases.size());
        return it->second;
    }
#endif
    void append_product(Row& out, const Row& a, const Row& b) {
        if (a.empty() || b.empty()) return;
        if (a == b || b == Row{0}) out.insert(out.end(),a.begin(),a.end());
        else if (a == Row{0}) out.insert(out.end(),b.begin(),b.end());
        else {
#ifdef PI200_EXTENDED
            if (a.size()*b.size()>product_limit) {
                Id i=abbreviation(a.size()>=b.size() ? a : b);
                const Row& shorter=a.size()>=b.size() ? b : a;
                if (shorter.size()>16) out.push_back(times(i,abbreviation(shorter)));
                else for (Id j : shorter) out.push_back(times(i,j));
                return;
            }
#else
            if (a.size()*b.size() > 180000 || out.size() > 900000) throw Omit{};
#endif
            for (Id x : a)
                for (Id y : b) out.push_back(times(x,y));
        }
    }
    Row product(const Row& a, const Row& b) {
        Row r;
        append_product(r,a,b);
        normalize(r);
        return r;
    }
} ring;
