"""Bounds from baseline_787 and the conditional baseline_754. See math/41-incoming37 and subsequent proofs.

Run with Python 3.11 or later. Only --generate needs SciPy. Verification uses
integer arithmetic on the new row combinations and the inherited list of pairs.
"""
import argparse
import csv
from fractions import Fraction
import json
from math import lcm
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

DATA = Path(__file__).resolve().parent
model = runpy.run_path(str(DATA / 'baseline_787/bounds.py'))
F20 = {(1, 1): 55, (1, 2): 56, (1, 3): 72, (-1, 3): 49}
F177 = {(1, 1): 53, (1, 2): 54, (1, 3): 71, (-1, 3): 49}
LINE20 = {**F177, (1, 3): 70}
COMPRESSED = {**LINE20, (1, 1): 52, (1, 2): 53}
JUMP15 = {**COMPRESSED, (1, 1): 51}
F24 = {(1, 1): 50, (1, 2): 52, (1, 3): 68, (-1, 3): 49}
JUMP21 = {**F24, (1, 1): 49}
FIFTH = {**JUMP21, (1, 1): 48, (1, 2): 50}
MASK9 = {(1, 1): 47, (1, 2): 49, (1, 3): 68, (-1, 3): 48}
INTO25 = {(1, 1): 46, (1, 2): 48, (1, 3): 66, (-1, 3): 48}
FOUR_LATE = {**INTO25, (-1, 3): 44}
DEGREE73 = {(1, 1): 44, (1, 2): 46, (1, 3): 64, (-1, 3): 44}
SIX = {**DEGREE73, (1, 3): 62, (-1, 3): 42}
SEVEN = {**DEGREE73, (1, 3): 61, (-1, 3): 41}
GRADE13 = {(1, 1): 44, (1, 2): 45, (1, 3): 60, (-1, 3): 40}
FIVE_LATE = {(1, 1): 43, (1, 2): 44, (1, 3): 58, (-1, 3): 38}
CONDITIONAL = {**FIVE_LATE, (1, 3): 56}
CHECKPOINT = {(1, 1): 43, (1, 2): 44, (1, 3): 57, (-1, 3): 41}
INCOMING37 = {(1, 1): 42, (1, 2): 43, (1, 3): 55, (-1, 3): 39}
GRADE27 = {(1, 1): 40, (1, 2): 41, (1, 3): 53, (-1, 3): 37, (0, 1): 14}
GRADE20 = {(1, 1): 40, (1, 2): 41, (1, 3): 52, (-1, 3): 36}
SPLIT201 = {**GRADE20, (-1, 3): 34}
INTO26 = {(1, 1): 39, (1, 2): 40, (1, 3): 50, (-1, 3): 32}
THROUGH28 = {(1, 1): 38, (1, 2): 39, (1, 3): 49, (-1, 3): 31, (-1, 1): 7, (0, 1): 13}
NO15 = {**THROUGH28, (-1, 3): 29, (-1, 1): 5, (0, 1): 12}
NO17 = {**NO15, (-1, 1): 4}
INTO30 = {(1, 1): 37, (1, 2): 38, (1, 3): 47, (-1, 3): 27, (-1, 1): 3, (0, 1): 12}
NU20 = {**INTO30, (-1, 3): 26, (-1, 1): 2}
SIGMA20 = {**NU20, (-1, 3): 24, (0, 1): 11}
NU14 = {**SIGMA20, (-1, 3): 22, (-1, 1): 0}
SIGMA12 = {**NU14, (-1, 3): 21, (-1, 1): -1}
NU22 = {**SIGMA12, (-1, 3): 18, (-1, 1): -2, (0, 1): 10, (-1, -1): -4}
GRADE18 = {**NU22, (-1, 3): 14, (-1, 1): -4, (0, 1): 9, (-1, -1): -6}
TARGETS = {**GRADE18, (-1, -1): -18}
GRADE21 = {**TARGETS, (-1, -1): -19}
TAIL = {**GRADE21, (-1, -1): -20}
THREE_TESTS = {(1, 1): 35, (1, 2): 38, (1, 3): 46, (-1, 3): 11,
               (-1, 1): -5, (0, 1): 8, (-1, -1): -20}
JOINT = {**THREE_TESTS, (1, 1): 34, (1, 2): 37, (1, 3): 45}
GRADE23 = {(1, 1): 34, (1, 2): 37, (1, 3): 44, (-1, 3): 6,
           (-1, 1): -8, (0, 1): 7, (-1, -1): -21}
SHARED21 = {**GRADE23, (-1, 3): 5, (-1, 1): -9, (-1, 0): -16}
RESERVE = {**SHARED21, (1, 3): 43}
MOORE = {**RESERVE, (1, 2): 36, (1, 3): 41, (-1, 3): 2, (-1, 1): -10, (0, 1): 6}
MASK68 = {**MOORE, (-1, 3): 1, (-1, 1): -11, (-1, 0): -17}
STABLE29 = {(1, 1): 34, (1, 2): 35, (1, 3): 40, (-1, 3): -1,
            (-1, 1): -13, (0, 1): 6, (-1, -1): -22, (-1, 0): -19}
TARGETS15 = {**STABLE29, (-1, -1): -23}
GRADE18_19 = {**TARGETS15, (-1, 3): -2, (-1, 1): -14}
UNIT32 = {**GRADE18_19, (1, 1): 33}
LAMBDA = {**UNIT32, (-1, 3): -3, (-1, 1): -15, (-1, 0): -20}
RANK21 = {**LAMBDA, (-1, 0): -21}
INCOMING19 = {**RANK21, (1, 2): 34, (1, 3): 38, (-1, 3): -6, (-1, 1): -16, (0, 1): 5}
PRODUCTS = {**INCOMING19, (-1, -1): -24}
RANK_ONE = {**PRODUCTS, (-1, -1): -25, (-1, 0): -22, (-1, 1): -17, (-1, 3): -7}
NO29 = {**RANK_ONE, (-1, -1): -26}
AFTER28 = {**NO29, (-1, -1): -27, (-1, 0): -23, (-1, 1): -18, (-1, 3): -8}
BEFORE_THETA = {**AFTER28, (-1, -2): -28, (-1, 0): -24, (0, 1): 4,
                (1, 3): 37, (-1, 1): -20, (-1, 3): -12}
BEFORE_B30 = {**BEFORE_THETA, (-1, -1): -28, (-1, 0): -25, (-1, 1): -21, (-1, 3): -13}
BEFORE_I18 = {**BEFORE_B30, (-1, 0): -26, (0, 1): 3, (-1, 1): -23, (-1, 3): -17}
BOUNDS = {**BEFORE_I18, (1, 2): 33, (1, 3): 35}
DOUBLING = DATA.parent / 'math' / '34-doubling'


def first_restrictions():
    rows = model['restrictions']()
    extra, ends, acc = model['extra'], model['ends'], model['acc']
    extra(rows, 'filtration 37 split rank at least one', -1, (-1, ['a37']))
    extra(rows, 'remaining direction at 17', 0, ends(17), (-1, ['y17']))
    extra(rows, 'coextension at 18 and 20', 5, ends(18) + ends(20),
          (-1, ['y20', 'z12', 'I13', 'I17'] + acc('i', 15, 20)))
    return rows


def comparison_restrictions():
    rows = first_restrictions()
    extra, acc = model['extra'], model['acc']
    # Three separate rank losses from the same coefficient.
    for key in ('z14', 'z15', 'i19'):
        extra(rows, 'p2099 forces ' + key, -1, (-1, [key]))
    # The two new Y boundaries do not erase any retained test. The
    # earlier payments at 21 and 24 remain separate. Omit the auxiliary
    # Moore allowance q17a from this count of ordinary losses.
    tests = [f'y{s}' for s in (16, 17, 19, 20, 21, 22, 24, 25, 26, 29, 30)]
    extra(rows, 'four separate Y boundaries through 30', -4,
          tests, (-1, acc('z', 12, 28)))
    # The known noncycle at Z16[16] is in the kernel of the split tests.
    extra(rows, 'split tests through 17 with Z16 kernel', -5,
          (-1, acc('a', 15, 17) + acc('I', 15, 17)))
    return rows


def filtration20_restrictions():
    rows = comparison_restrictions()
    model['extra'](rows, 'coextension through 20', 1, model['ends'](20),
                   (-1, ['y20', 'i18', 'i19']))
    return rows


def degree177_restrictions():
    rows = filtration20_restrictions()
    for key in ('z17', 'i20'):
        model['extra'](rows, 'degree 177 forces ' + key, -1, (-1, [key]))
    return rows


def line20_restrictions():
    rows = degree177_restrictions()
    model['extra'](rows, 'coextension with the line at 20', 0, model['ends'](20),
                   (-1, ['y20', 'i18', 'i19']))
    return rows


def compression_restrictions():
    rows = line20_restrictions()
    model['extra'](rows, 'compressed third differential at 18', -1, (-1, ['z18']))
    return rows


def jump15_restrictions():
    rows = compression_restrictions()
    model['extra'](rows, 'jump to 15 or outgoing at 13', -1, (-1, ['m13.15', 'z13']))
    return rows


def filtration24_restrictions():
    rows = jump15_restrictions()
    model['extra'](rows, 'fourth differential to 24', -1, (-1, ['i24']))
    return rows


def jump21_restrictions():
    rows = filtration24_restrictions()
    model['extra'](rows, 'jump to 21 or extra loss', -4,
                   (-1, ['m17.21', 'z17', 'i19', 'i20', 'i21']))
    return rows


def fifth_restrictions():
    rows = jump21_restrictions()
    for key, loss in [('z17', 2), ('z20', 1)]:
        model['extra'](rows, 'obstruction through five grades at ' + key[1:],
                       -loss, (-1, [key]))
    return rows


def mask9_restrictions():
    rows = fifth_restrictions()
    model['extra'](rows, 'two outgoing ranks at 20', -2, (-1, ['z20']))
    return rows


def into25_restrictions():
    rows = mask9_restrictions()
    model['extra'](rows, 'fifth differential to 25', -1, (-1, ['i25']))
    return rows


def four_late_restrictions():
    rows = into25_restrictions()
    acc = model['acc']
    for s in range(12, 18):
        model['extra'](rows, f'four later images separate from {s} through 17', -4,
                       acc('I', s, 17), (-1, acc('i', s+2)))
    return rows


def restrictions():
    rows = four_late_restrictions()
    # z counts outgoing losses from stem 200. I and i account for the
    # sources and targets of the same incoming differentials.
    for key, loss in [('z16', 1), ('i19', 2), ('I16', 2)]:
        model['extra'](rows, 'degree 73 forces ' + key, -loss, (-1, [key]))
    return rows


def doubling_restrictions(through_21=True):
    rows = restrictions()
    # Keep a single definition of the joint comparison row in the chart replay.
    replay = runpy.run_path(str(DOUBLING / 'replay.py'))
    replay['add'](rows, model)
    if through_21:
        replay['add21'](rows, model)
    return rows


def grade13_restrictions():
    rows = doubling_restrictions()
    model['extra'](rows, 'fifth differential out of grade 13', -1, (-1, ['z13']))
    # The seven tests only need the primary comparison at Y17.
    # The new Y18 boundary cannot pay for a loss of that test (math/37).
    cost, terms = rows['seven ranks on doubles']
    rows['reserve the outgoing rank at 13'] = (cost - 1, terms.copy())
    return rows


def five_late_restrictions():
    rows = grade13_restrictions()
    model['extra'](rows, 'two fifth differentials to grade 25', -2, (-1, ['i25']))
    # Five dimensions with sources above 17, including both fifth images.
    acc = model['acc']
    for s in range(12, 18):
        model['extra'](rows, f'five later images separate from {s} through 17', -5,
                       acc('I', s, 17), (-1, acc('i', s+2)))
    return rows


def nu_restrictions():
    rows = five_late_restrictions()
    # The third differential Z17[2] -> X20[8] is one of the I17 losses.
    model['extra'](rows, 'third differential from 17', -1, (-1, ['I17']))
    # The extension over the nu cone links the tests at 18 and 19.
    # Earlier connecting classes are charged once across the two grades.
    cost, old = rows['reserve the outgoing rank at 13']
    new = {key: 1 for key in model['ends'](15) + model['ends'](18) + ['i18']}
    new.update(I12=-1, I13=-1)
    assert cost == -2 and old.keys().isdisjoint(new)
    rows['extension over the nu cone'] = (cost + 2, old | new)
    return rows


def without_split(rows):
    assert rows.pop('filtration 37 split rank at least one') == (-1, {'a37': -1})
    return rows


def incoming37_restrictions():
    rows = without_split(nu_restrictions())
    extra, acc = model['extra'], model['acc']
    extra(rows, 'fourth image in grade 37', -1, (-1, ['i37']))
    for s in range(12, 18):
        extra(rows, f'six later images separate from {s} through 17', -6,
              acc('I', s, 17), (-1, acc('i', s+2)))
    return rows


def grade27_restrictions():
    rows = incoming37_restrictions()
    extra = model['extra']
    extra(rows, 'another outgoing rank at 21', -2, (-1, ['z21']))
    extra(rows, 'another outgoing rank at 20 or 22', -3, (-1, ['z20', 'z22']))
    # One fewer direction at 21. Of the two new losses at most one
    # can erase a test, since only the target at Y27 is used.
    cost, terms = rows['extension over the nu cone']
    rows['reserve one of the losses through 27'] = (cost-2, terms.copy())
    return rows


def third_at20_restrictions():
    rows = grade27_restrictions()
    model['extra'](rows, 'three outgoing ranks at 20', -3, (-1, ['z20']))
    return rows


def split201_restrictions():
    rows = third_at20_restrictions()
    runpy.run_path(str(DATA.parent / 'math/44-doubling/verify.py'))['add'](rows, model)
    return rows


def into26_restrictions():
    rows = split201_restrictions()
    runpy.run_path(str(DATA.parent / 'math/44-doubling/verify.py'))['add_late'](rows, model)
    return rows


def through28_restrictions():
    rows = into26_restrictions()
    runpy.run_path(str(DATA.parent / 'math/44-doubling/verify.py'))['add28'](rows, model)
    cost, terms = rows['reserve one of the losses through 27']
    # The sixth differential has target Y28, outside the tested grades.
    rows['reserve the sixth differential at 22'] = (cost-1, terms.copy())
    return rows


def no15_restrictions():
    rows = through28_restrictions()
    model['extra'](rows, 'no doubles in filtration 15', 0, model['ends'](15))
    return rows


def no17_restrictions():
    rows = no15_restrictions()
    model['extra'](rows, 'no doubles in filtration 17', 0, model['ends'](17))
    return rows


def into30_restrictions():
    rows = no17_restrictions()
    runpy.run_path(str(DATA.parent / 'math/44-doubling/verify.py'))['add30'](rows, model)
    return rows


def nu20_restrictions():
    rows = into30_restrictions()
    runpy.run_path(str(DATA.parent / 'math/44-doubling/verify.py'))['add_nu20'](rows, model)
    return rows


def sigma20_restrictions():
    rows = nu20_restrictions()
    runpy.run_path(str(DATA.parent / 'math/44-doubling/verify.py'))['add_sigma20'](rows, model)
    return rows


def nu14_restrictions():
    rows = sigma20_restrictions()
    extra, ends = model['extra'], model['ends']
    x, y = ends(18) + ['i18'], ends(19) + ['i19']
    for key, cap, terms in [('18', 2, x), ('19', 3, y), ('18 and 19', 5, x+y)]:
        extra(rows, 'remove all top symbols at 14 for ' + key, cap,
              terms, (-1, ['I12']))
    return rows


def sigma12_restrictions():
    rows = nu14_restrictions()
    runpy.run_path(str(DATA.parent / 'math/44-doubling/verify.py'))['add_sigma12'](rows, model)
    return rows


def nu22_restrictions():
    rows = sigma12_restrictions()
    runpy.run_path(str(DATA.parent / 'math/47-nu22/verify.py'))['add'](rows, model)
    return rows


def grade18_restrictions():
    rows = nu22_restrictions()
    model['extra'](rows, 'bit one at grade 18', 1, model['ends'](18) + ['i18'])
    return rows


def targets_restrictions():
    rows = grade18_restrictions()
    model['extra'](rows, 'targets in degree 199', 25, [f'z{s}' for s in range(13, 36)])
    return rows


def grade21_restrictions():
    rows = targets_restrictions()
    model['extra'](rows, 'absolute nu test at grade 21', 1, model['ends'](21) + ['i21'])
    return rows


def tail_restrictions():
    rows = grade21_restrictions()
    model['extra'](rows, 'settled tail in degree 199', 24, [f'z{s}' for s in range(13, 36)])
    return rows


def three_test_restrictions():
    rows = tail_restrictions()
    extra, acc = model['extra'], model['acc']
    extra(rows, 'double from 15 or loss', -2, (-1, ['m15.18', 'z15', 'i18']))
    runpy.run_path(str(DATA.parent / 'math/52-middle/replay.py'))['add'](rows, model)
    extra(rows, 'no later outgoing at 30 or 34', 0, ['z30', 'z34'])
    # The two target savings in stem 199 occur in different grades.
    extra(rows, 'eta on the remaining target at 32', 23, acc('z', 13, 35), (-1, ['i34']))
    extra(rows, 'eta on both targets at 29 and 32', 22, acc('z', 13, 35),
          (-1, ['i32', 'i34']))
    return rows


def joint_restrictions():
    rows = three_test_restrictions()
    model['extra'](rows, 'joint loss at 19 or 21', -3, (-1, ['z19', 'z21']))
    return rows


def grade23_restrictions():
    rows = joint_restrictions()
    model['extra'](rows, 'no extra incoming or double at grade 23', 0,
                   model['ends'](23) + ['i23'])
    return rows


def shared21_restrictions():
    rows = grade23_restrictions()
    # The loss at Y21 and the double at X21 share a rank. This includes
    # the two independent target savings at Y29 and Y32.
    model['extra'](rows, 'shared rank at grade 21', 20,
                   model['acc']('z', 13, 35) + model['ends'](21),
                   (-1, ['i32', 'i34', 'i18', 'i19', 'z12']))
    return rows


def reserve_restrictions():
    rows = shared21_restrictions()
    # Fifteen outgoing ranks in these sources have targets at or below 28.
    model['extra'](rows, 'primary tests at 29 and 30 after fifteen losses', -13,
                   model['ends'](29) + model['ends'](30) + ['i29', 'i30'],
                   (-1, model['acc']('z', 12, 27)))
    return rows


def moore_restrictions():
    rows = reserve_restrictions()
    # Section 57 gives a fifth differential from 12 to 17. It accounts
    # for one more rank before the primary tests at 29 and 30.
    model['extra'](rows, 'fifth differential from grade 12', -1, (-1, ['z12']))
    model['extra'](rows, 'primary tests at 29 and 30 after sixteen losses', -14,
                   model['ends'](29) + model['ends'](30) + ['i29', 'i30'],
                   (-1, model['acc']('z', 12, 27)))
    return rows


def mask68_restrictions():
    rows = moore_restrictions()
    # Retaining mask 68 at grade 14 removes the z12 term from section 55.
    model['extra'](rows, 'shared rank at grade 21 retaining mask 68', 20,
                   model['acc']('z', 13, 35) + model['ends'](21),
                   (-1, ['i32', 'i34', 'i18', 'i19']))
    return rows


def stable29_restrictions():
    rows = mask68_restrictions()
    model['extra'](rows, 'seventh differential out of grade 29', -1, (-1, ['z29']))
    return rows


def targets15_restrictions():
    rows = stable29_restrictions()
    extra, acc, ends = model['extra'], model['acc'], model['ends']
    # Section 55 gives this bound separately from the joint loss at 19 and 21.
    extra(rows, 'Moore comparison at 21', -3, (-1, ['z21']))
    extra(rows, 'no extra outgoing at 32', 0, ['z32'])
    # Section 60-targets15 shares one loss between Y29 and Y31.
    z = acc('z', 13, 35)
    extra(rows, 'targets at 29 and 31', 23, z + ['z29'], (-1, ['i34']))
    extra(rows, 'targets at 21, 29 and 31', 21, z + ['z29'] + ends(21),
          (-1, ['i34', 'i18', 'i19']))
    extra(rows, 'targets from grade 15', 18, acc('z', 15, 35), (-1, ['i32', 'i34']))
    extra(rows, 'targets from grade 15 sharing 29 and 31', 19,
          acc('z', 15, 35) + ['z29'], (-1, ['i34']))
    extra(rows, 'primary test at 29 reserving the loss at 23', -15,
          ends(29) + ['i29', 'z23'], (-1, acc('z', 12, 27)))
    return rows


def grade18_19_restrictions():
    rows = targets15_restrictions()
    extra, acc, ends = model['extra'], model['acc'], model['ends']
    extra(rows, 'doubles from grade 16 land in grade 30 or higher', 0,
          [model['x'](s, t) for s, t in model['edges'] if s >= 16 and t < 30])
    extra(rows, 'doubles from 15 through 21', 1, ['m15.18', 'm15.19', 'm15.21'])
    # Section 60-grade18 charges both doubles against the rank at Y21.
    z = acc('z', 13, 35) + ends(19) + ends(21)
    extra(rows, 'shared ranks at 19 and 21', 20, z,
          (-1, ['i32', 'i34', 'i19']), (-2, ['i18']))
    extra(rows, 'shared ranks at 19 and 21 with targets at 29 and 31', 21,
          z + ['z29'], (-1, ['i34', 'i19']), (-2, ['i18']))
    return rows


def unit32_restrictions():
    rows = grade18_19_restrictions()
    extra, ends = model['extra'], model['ends']
    # Section 61 uses the individual first coordinate of a nu product.
    losses = ['z13', 'z14', 'i19'] + ends(19)
    extra(rows, 'unit 32 at 13 with the correction from 15', -6,
          (-1, losses + ['z15']))
    extra(rows, 'unit 32 at 13 reserving doubles from 15', -5,
          ['m15.18'], (-1, losses + ['i18'] + ends(18)))
    return rows


def lambda_restrictions():
    rows = unit32_restrictions()
    extra, acc, ends = model['extra'], model['acc'], model['ends']
    # Section 62 forces lambda = 1. There is no extra rank at Y31.
    # Keep the separate bounds A29 <= i32 and A32 <= i34.
    z = acc('z', 13, 35)
    extra(rows, 'targets excluding the extra rank at 31', 21, z,
          (-1, ['i32', 'i34']))
    extra(rows, 'targets from 15 excluding the extra rank at 31', 17,
          acc('z', 15, 35), (-1, ['i32', 'i34']))
    extra(rows, 'shared rank at 21 excluding the extra rank at 31', 19,
          z + ends(21), (-1, ['i32', 'i34', 'i18', 'i19']))
    extra(rows, 'shared ranks at 19 and 21 excluding the extra rank at 31', 19,
          z + ends(19) + ends(21), (-1, ['i32', 'i34', 'i19']), (-2, ['i18']))
    return rows


def rank21_restrictions():
    rows = lambda_restrictions()
    extra, acc, ends = model['extra'], model['acc'], model['ends']
    # Section 65 gives the common final target for sources 21 and 23.
    extra(rows, 'last rank at 30 from 21 or 23', 4, ['z21', 'z23'])
    # Section 68 gives r + c19 + c21 <= 3 + i18.
    extra(rows, 'shared ranks with Moore lifts through 21', 21,
          acc('z', 13, 35) + ends(19) + ends(21), (-1, ['i32', 'i34', 'i18']))
    return rows


def incoming19_restrictions():
    rows = rank21_restrictions()
    # Section 69 forces a new boundary beyond the two third images at 19.
    model['extra'](rows, 'incoming boundary at 18 or 19', -3, (-1, ['i18', 'i19']))
    # The ninth differential vanishes at 21 by section 70.
    model['extra'](rows, 'outgoing rank at 21', 3, ['z21'])
    # The seventh loss from 23 and the eighth image from 22 in
    # section 70 are detected by the same scalar.
    model['extra'](rows, 'incoming at 30 from 22', -1, ['z23'], (-1, ['i30']))
    # Section 72 detects the missing direction at 19. The grade cap
    # i19 + c19 <= 3 then forces all jumps ending at 19 to vanish.
    model['extra'](rows, 'third incoming direction at 19', -3, (-1, ['i19']))
    return rows


def product_restrictions():
    rows = incoming19_restrictions()
    # Section 74 gives r <= 2. In the target count of section 62
    # this saves one dimension independently of the two high ranks.
    model['extra'](rows, 'common annihilator of the two product images', 20,
                   model['acc']('z', 13, 35), (-1, ['i32', 'i34']))
    return rows


def rank_one_restrictions():
    rows = product_restrictions()
    # The remaining sphere product vanishes in the quotient at 21.
    # Thus r=1 in the same target count, giving U <= 2+i32+i34.
    model['extra'](rows, 'single incoming line at 21', 19,
                   model['acc']('z', 13, 35), (-1, ['i32', 'i34']))
    return rows


def no29_restrictions():
    rows = rank_one_restrictions()
    # Section 75 excludes A29. With r=1 this gives U <= 2+i34.
    # The sum from 13 through 35 counts 17 original losses plus U.
    model['extra'](rows, 'no extra rank at 29', 19,
                   model['acc']('z', 13, 35), (-1, ['i34']))
    return rows


def current_restrictions():
    rows = no29_restrictions()
    # A_28.md gives A28 = 0. Only A30 and A32 remain, with A32 <= i34.
    model['extra'](rows, 'no extra rank at 28 or 29', 18,
                   model['acc']('z', 13, 35), (-1, ['i34']))
    return rows


def generate_duals(rows, goals):
    """Find candidate weights. The exact check below decides their validity."""
    from scipy.optimize import linprog

    names = sorted({k for _, terms in rows.values() for k in terms})
    matrix = [[terms.get(k, 0) for k in names] for _, terms in rows.values()]
    rhs = [c for c, _ in rows.values()]
    duals = {}
    for key, target in goals.items():
        result = linprog([-target.get(k, 0) for k in names], matrix, rhs, method='highs')
        if not result.success:
            raise RuntimeError(result.message)
        weights = [Fraction(-float(x)).limit_denominator(100000)
                   for x in result.ineqlin.marginals]
        den = lcm(*(x.denominator for x in weights))
        coeff = {k: int(x * den) for k, x in zip(rows, weights, strict=True) if x}
        numerator = sum(rows[k][0] * w for k, w in coeff.items())
        duals[key] = dict(den=den, numerator=numerator, rows=coeff)
    return duals


def check(generate=False):
    first = json.loads((DATA / 'duals_filtration17.json').read_text())
    directions = {f'{u},3': model['objective'](u, 3) for u in (-1, 1)}
    assert model['verify'](first_restrictions(), directions, first) == {'-1,3': 54, '1,3': 75}

    rows = nu_restrictions()
    goals = {f'{u},{v}': model['objective'](u, v) for u, v in INCOMING37}
    before = json.loads((DATA / 'duals_comparison.json').read_text())
    assert model['verify'](comparison_restrictions(), goals, before) == {
        '1,1': 54, '1,2': 55, '1,3': 72, '-1,3': 50,
    }
    def verify_caps(rows, duals, expected):
        v = model['verify'](rows, goals, duals)
        caps = {(u, w): v[f'{u},{w}'] + u for (u, w) in expected}
        assert caps == expected, caps

    verify_caps(filtration20_restrictions(),
                json.loads((DATA / 'duals_filtration20.json').read_text()), F20)
    middle = DATA / 'duals_degree177.json'
    if generate:
        m = generate_duals(degree177_restrictions(), goals)
        middle.write_text(json.dumps(m, indent=1) + '\n')
    verify_caps(degree177_restrictions(), json.loads(middle.read_text()), F177)
    verify_caps(line20_restrictions(), json.loads((DATA / 'duals_line20.json').read_text()),
                LINE20)

    verify_caps(compression_restrictions(),
                json.loads((DATA / 'duals_compression.json').read_text()), COMPRESSED)
    verify_caps(jump15_restrictions(), json.loads((DATA / 'duals_jump15.json').read_text()),
                JUMP15)
    verify_caps(filtration24_restrictions(),
                json.loads((DATA / 'duals_filtration24.json').read_text()), F24)
    verify_caps(jump21_restrictions(),
                json.loads((DATA / 'duals_jump21.json').read_text()), JUMP21)
    verify_caps(fifth_restrictions(),
                json.loads((DATA / 'duals_fifth.json').read_text()), FIFTH)
    path9 = DATA / 'duals_mask9.json'
    if generate:
        m = generate_duals(mask9_restrictions(), goals)
        path9.write_text(json.dumps(m, indent=1) + '\n')
    verify_caps(mask9_restrictions(), json.loads(path9.read_text()), MASK9)
    verify_caps(into25_restrictions(),
                json.loads((DATA / 'duals_into25.json').read_text()), INTO25)
    verify_caps(four_late_restrictions(),
                json.loads((DATA / 'duals_late.json').read_text()), FOUR_LATE)
    verify_caps(restrictions(),
                json.loads((DATA / 'duals_degree73.json').read_text()), DEGREE73)
    def check_doubling(rowset, name, expected):
        duals = json.loads((DOUBLING / name).read_text())
        v = model['verify'](rowset, directions, duals)
        assert {**DEGREE73, (1, 3): v['1,3']+1, (-1, 3): v['-1,3']-1} == expected

    check_doubling(doubling_restrictions(False), 'duals.json', SIX)
    check_doubling(doubling_restrictions(), 'duals21.json', SEVEN)
    verify_caps(grade13_restrictions(),
                json.loads((DATA / 'duals_grade13.json').read_text()), GRADE13)
    verify_caps(five_late_restrictions(),
                json.loads((DATA / 'duals_five_late.json').read_text()), FIVE_LATE)
    path = DATA / 'duals_nu.json'
    duals = generate_duals(rows, goals) if generate else json.loads(path.read_text())
    values = model['verify'](rows, goals, duals)
    # The model counts a-1. Add the split high summand after flooring.
    caps = {(u, v): values[f'{u},{v}'] + u for u, v in INCOMING37}
    assert caps == CONDITIONAL, caps

    with (DATA / 'baseline_754/allowed.csv').open(newline='') as f:
        header, *previous = csv.reader(f)
    def fits(a, b, limits):
        return all(u*a + v*b <= cap for (u, v), cap in limits.items())

    kept, dropped, early = [], [], []
    for row in previous:
        a, b = map(int, row[:2])
        assert list(map(int, row[2:])) == [a+b, a+2*b, a+3*b]
        if 3*b-a > 53 or a+3*b > 76:
            early.append((a, b))
        (kept if fits(a, b, caps) else dropped).append(row)
    assert sorted(early) == [(6, 20), (9, 21), (14, 21), (17, 20), (20, 19), (23, 18)]
    assert (len(previous), len(kept), len(dropped)) == (754, 406, 348)
    # Independently describe the complete projection, including its edges.
    expected = [(a, b) for b in range(16) for a in range(4, 44)
                if a + b <= 43 and a + 2*b <= 44 and a + 3*b <= 56 and 3*b - a <= 38]
    assert [tuple(map(int, row[:2])) for row in kept] == expected

    points = [tuple(map(int, row[:2])) for row in previous]
    steps = [{**F20, (1, 3): 73}, F20, F177, LINE20, COMPRESSED, JUMP15, F24, JUMP21,
             FIFTH, MASK9, INTO25, FOUR_LATE, DEGREE73, SIX, SEVEN, GRADE13, FIVE_LATE, CONDITIONAL]
    sets = [{p for p in points if fits(*p, limits)} for limits in steps]
    assert all(right < left for left, right in zip(sets, sets[1:]))
    assert list(map(len, sets)) == [674, 670, 632, 628, 611, 609, 586, 583, 551, 530, 509, 501, 463, 457, 453, 435, 412, 406]
    assert sets[0] - sets[1] == {(22, 17), (19, 18), (16, 19), (13, 20)}
    assert sets[2] - sets[3] == {(20, 17), (17, 18), (14, 19), (11, 20)}
    assert sets[3] - sets[4] == {(53, 0)} | {(54 - 2*b, b) for b in range(1, 17)}
    assert sets[4] - sets[5] == {(52, 0), (51, 1)}

    edge24 = {(51, 0), (50, 1)} | {(53 - 2*b, b) for b in range(2, 17)}
    edge24 |= {(r - 3*b, b) for r in (69, 70) for b in range(17, 20)}
    assert sets[5] - sets[6] == edge24
    assert sets[6] - sets[7] == {(50, 0), (49, 1), (48, 2)}

    fifth = {(49 - b, b) for b in range(3)} | {(17, 17)}
    fifth |= {(r - 2*b, b) for r in (51, 52) for b in range(3, 17)}
    assert sets[7] - sets[8] == fifth

    mask9 = {(48 - b, b) for b in range(3)} | {(5, 18), (8, 19)}
    mask9 |= {(50 - 2*b, b) for b in range(3, 19)}
    assert sets[8] - sets[9] == mask9
    into25 = {(47 - b, b) for b in range(3)} | {(10, 19), (11, 19)}
    into25 |= {(49 - 2*b, b) for b in range(3, 19)}
    assert sets[9] - sets[10] == into25

    late = {(a, 17) for a in range(4, 7)} | {(a, 18) for a in range(6, 10)} | {(9, 19)}
    assert sets[10] - sets[11] == late
    degree73 = {(r-b, b) for r in (45, 46) for b in range(3)}
    degree73 |= {(r-2*b, b) for r in (47, 48) for b in range(3, 19)}
    assert sets[11] - sets[12] == degree73
    assert sets[12] - sets[13] == {(4, 16), (5, 16), (7, 17), (8, 17), (12, 17), (10, 18)}

    assert sets[13] - sets[14] == {(6, 16), (14, 16), (9, 17), (11, 17)}

    edge13 = {(46-2*b, b) for b in range(2, 16)}
    assert sets[14] - sets[15] == edge13 | {(4, 15), (7, 16), (13, 16), (10, 17)}

    fifth25 = {(44, 0)} | {(45-2*b, b) for b in range(1, 15)}
    fifth25 |= {(a, 15) for a in (5, 6, 14, 15)} | {(a, 16) for a in (8, 9, 11, 12)}
    assert sets[15] - sets[16] == fifth25
    assert sets[16] - sets[17] == {(18, 13), (15, 14), (16, 14), (12, 15), (13, 15), (10, 16)}

    if generate:
        path.write_text(json.dumps(duals, indent=1) + '\n')
    def check_csv(name, pairs):
        output = ''.join(','.join(row) + '\n' for row in [header] + pairs)
        if generate:
            (DATA / name).write_text(output)
        assert (DATA / name).read_text() == output, name

    check_csv('conditional_406.csv', kept)
    print('Historical split calculation (superseded)', len(previous), '->', len(previous)-len(early),
          '->', ' -> '.join(str(len(s)) for s in sets))

    # Start again before the December 23 split. Neither the proposed
    # survival nor the possible incoming fourth differential is imposed.
    with (DATA / 'baseline_787/allowed.csv').open(newline='') as f:
        old_header, *baseline = csv.reader(f)
    assert old_header == header and len(baseline) == 787
    original = set()
    for row in baseline:
        a, b = map(int, row[:2])
        assert list(map(int, row[2:])) == [a+b, a+2*b, a+3*b]
        original.add((a, b))
    assert len(original) == len(baseline) and set(points) <= original

    stages = [
        ('degree73', restrictions(), (44, 46, 64, 47), 486),
        ('six', doubling_restrictions(False), (44, 46, 63, 45), 481),
        ('seven', doubling_restrictions(), (44, 46, 62, 44), 477),
        ('grade13', grade13_restrictions(), (44, 45, 61, 43), 459),
        ('five_late', five_late_restrictions(), (43, 44, 59, 41), 435),
        ('nu', nu_restrictions(), tuple(CHECKPOINT.values()), 430),
    ]
    history = DATA / 'duals_without_split.json'
    old_path = DATA / 'duals_incoming37.json'
    proofs = {} if generate else json.loads(history.read_text())
    remaining = original
    counts = [len(original)]
    for name, system, limits, count in stages:
        without_split(system)
        bounds = dict(zip(INCOMING37, limits, strict=True))
        if generate:
            proofs[name] = generate_duals(system, goals)
        verify_caps(system, proofs[name], bounds)
        selected = {p for p in original if fits(*p, bounds)}
        assert selected < remaining and len(selected) == count
        counts.append(count)
        remaining = selected
    assert set(proofs) == {name for name, *_ in stages}
    assert remaining == {(a, b) for b in range(17) for a in range(3, 44)
                         if a+b <= 43 and a+2*b <= 44 and a+3*b <= 57 and 3*b-a <= 41}
    assert sets[-1] < remaining and len(remaining - sets[-1]) == 24
    rows = incoming37_restrictions()
    proof = generate_duals(rows, goals) if generate else json.loads(old_path.read_text())
    verify_caps(rows, proof, INCOMING37)
    selected = {p for p in original if fits(*p, INCOMING37)}
    assert selected == {(a, b) for b in range(16) for a in range(3, 43)
                        if a+b <= 42 and a+2*b <= 43 and a+3*b <= 55 and 3*b-a <= 39}
    assert selected < remaining and len(selected) == 406
    assert len(remaining - selected) == 24
    # The old conditional count also equalled 406, with different pairs.
    assert selected - sets[-1] == {(3, b) for b in range(15)} | {(6, 15)}
    assert sets[-1] - selected == ({(43, 0)} | {(44-2*b, b) for b in range(1, 13)}
                                   | {(56-3*b, b) for b in range(13, 16)})
    remaining = selected
    counts.append(len(remaining))
    if generate:
        old_path.write_text(json.dumps(proof, indent=1) + '\n')
        history.write_text(json.dumps(proofs, indent=1) + '\n')
    check_csv('incoming37_406.csv', [r for r in baseline
                                    if tuple(map(int, r[:2])) in remaining])

    for name, system, bounds, count in [
            ('duals_grade27.json', grade27_restrictions(), GRADE27, 369),
            ('duals_third_at20.json', third_at20_restrictions(), GRADE20, 365),
            ('duals_split201.json', split201_restrictions(), SPLIT201, 361),
            ('duals_into26.json', into26_restrictions(), INTO26, 338),
            ('duals_through28.json', through28_restrictions(), THROUGH28, 321),
            ('duals_no15.json', no15_restrictions(), NO15, 311),
            ('duals_no17.json', no17_restrictions(), NO17, 306),
            ('duals_into30.json', into30_restrictions(), INTO30, 284),
            ('duals_nu20.json', nu20_restrictions(), NU20, 277),
            ('duals_sigma20.json', sigma20_restrictions(), SIGMA20, 275),
            ('duals_nu14.json', nu14_restrictions(), NU14, 260),
            ('duals_sigma12.json', sigma12_restrictions(), SIGMA12, 251),
            ('duals_nu22.json', nu22_restrictions(), NU22, 238),
            ('duals_grade18.json', grade18_restrictions(), GRADE18, 212),
            ('duals_targets.json', targets_restrictions(), TARGETS, 158),
            ('duals_grade21.json', grade21_restrictions(), GRADE21, 150),
            ('duals_tail.json', tail_restrictions(), TAIL, 142),
            ('duals_three_tests.json', three_test_restrictions(), THREE_TESTS, 128),
            ('duals_joint.json', joint_restrictions(), JOINT, 119),
            ('duals_grade23.json', grade23_restrictions(), GRADE23, 101),
            ('duals_shared21.json', shared21_restrictions(), SHARED21, 99),
            ('duals_reserve.json', reserve_restrictions(), RESERVE, 98),
            ('duals_moore.json', moore_restrictions(), MOORE, 86),
            ('duals_mask68.json', mask68_restrictions(), MASK68, 84),
            ('duals_stable29.json', stable29_restrictions(), STABLE29, 69),
            ('duals_targets15.json', targets15_restrictions(), TARGETS15, 65),
            ('duals_grade18_19.json', grade18_19_restrictions(), GRADE18_19, 64),
            ('duals_unit32.json', unit32_restrictions(), UNIT32, 62),
            ('duals_lambda.json', lambda_restrictions(), LAMBDA, 59),
            ('duals_rank21.json', rank21_restrictions(), RANK21, 56),
            ('duals_incoming19.json', incoming19_restrictions(), INCOMING19, 49),
            ('duals_products.json', product_restrictions(), PRODUCTS, 46),
            ('duals_rank_one.json', rank_one_restrictions(), RANK_ONE, 40),
            ('duals_a29.json', no29_restrictions(), NO29, 36),
            ('duals.json', current_restrictions(), AFTER28, 30)]:
        goals = {f'{u},{v}': model['objective'](u, v) for u, v in bounds}
        path = DATA / name
        duals = generate_duals(system, goals) if generate else json.loads(path.read_text())
        verify_caps(system, duals, bounds)
        selected = {p for p in original if fits(*p, bounds)}
        assert selected < remaining and len(selected) == count
        remaining = selected
        counts.append(count)
        if generate:
            path.write_text(json.dumps(duals, indent=1) + '\n')
    assert remaining == {(a, b) for b in range(6)
                         for a in range(max(27-b, 23), min(33-b, 34-2*b, 38-3*b)+1)}
    # Section 75, early21.md. Keep the signed comparison conclusion on
    # individual signatures before projecting away the two early positions.
    # The exhaustive signature table is verified by math/74-global/inverse.py.
    with (DATA.parent/'math/74-global/late_signatures.csv').open() as f:
        signatures = [r for r in csv.DictReader(f) if int(r['A28'])==int(r['A29'])==0]
    def project(rs):
        return {(int(r['a']),int(r['b'])) for r in rs}
    assert len(signatures)==405 and project(signatures)==remaining
    valid=[r for r in signatures if r['state'][1]!='C' or r['state'][0]=='I']
    assert len(valid)==318
    early=project(valid)
    assert remaining-early=={(23,4),(23,5),(26,4)}
    counts.append(len(early))
    unhit=[r for r in valid if r['state'][1]!='I']
    assert len(unhit)==183
    before_theta=project(unhit)
    assert early-before_theta=={(27,0)}
    assert remaining-before_theta=={(23,4),(23,5),(26,4),(27,0)}
    assert before_theta=={p for p in original if fits(*p,BEFORE_THETA)}
    assert before_theta=={(a,b) for b in range(5)
                          for a in range(max(27-b,28-2*b,24),min(33-b,34-2*b,37-3*b)+1)}
    assert len(before_theta)==26
    counts.append(len(before_theta))

    # With i21 = theta = 0, c18+c21+u = 1-i18 forces state[1] = S
    # and u = S18 since u >= S18. In the pinch tests of math/75-h/w.py
    # A28 = A29 = 0 forces v = u and leaves this interval for w.
    split=[r for r in unhit if r['state'][1]=='S']
    assert len(split)==135
    def choices(r):
        u=int(r['state'][0]=='S')
        s30=int(r['state'][2]=='S')
        a30,a32=int(r['A30']),int(r['A32'])
        assert a30+s30>=1
        return range(max(0,u-a30*s30),min(u,a32)+1)
    current=[r for r in split if choices(r)]
    assert len(current)==117 and sum(len(choices(r)) for r in current)==120
    remaining=project(current)
    assert remaining==project(split)
    assert before_theta-remaining=={(24,3),(24,4),(25,2),(26,1)}
    assert remaining=={p for p in original if fits(*p,BEFORE_B30)}
    assert all(max(u*a+v*b for a,b in remaining)==cap for (u,v),cap in BEFORE_B30.items())
    assert remaining=={(a,b) for b in range(5)
                       for a in range(max(28-b,25),min(33-b,34-2*b,37-3*b)+1)}
    counts.append(len(remaining))
    # Section 75, b30.md. Apply c30 <= i18 before projection.
    latest = [r for r in current if r['state'][2]!='C' or r['state'][0]=='I']
    assert len(latest)==102 and sum(len(choices(r)) for r in latest)==105
    assert remaining-project(latest)=={(25,3),(25,4)}
    remaining=project(latest)
    assert remaining=={p for p in original if fits(*p,BEFORE_I18)}
    assert all(max(u*a+v*b for a,b in remaining)==cap for (u,v),cap in BEFORE_I18.items())
    assert remaining=={(a,b) for b in range(4)
                       for a in range(max(28-b,26),min(33-b,34-2*b,37-3*b)+1)}
    counts.append(len(remaining))
    # Section 75, i18.md. Z14[6] has connecting symbol X18[8].
    incoming = [r for r in latest if r['state'][0]=='I']
    assert len(incoming)==48 and all(len(choices(r))==1 for r in incoming)
    assert remaining-project(incoming)=={(27,3),(28,3),(30,2),(32,1)}
    remaining=project(incoming)
    assert remaining=={p for p in original if fits(*p,BOUNDS)}
    assert all(max(u*a+v*b for a,b in remaining)==cap for (u,v),cap in BOUNDS.items())
    assert remaining=={(a,b) for b in range(4)
                       for a in range(max(28-b,26),min(33-2*b,35-3*b)+1)}
    counts.append(len(remaining))
    allowed, excluded = [], []
    for row in baseline:
        (allowed if tuple(map(int, row[:2])) in remaining else excluded).append(row)
    assert len(allowed) == 16 and len(excluded) == 771
    check_csv('allowed.csv', allowed)
    check_csv('excluded.csv', excluded)
    print('Current calculation', ' -> '.join(map(str, counts)))
    print('Theta = 0 leaves 117 signatures with 120 refined witnesses over 22 pairs')
    print('c30 <= i18 leaves 102 signatures with 105 refined witnesses over 20 pairs')
    print('i18 = 1 leaves 48 signatures with one witness each over 16 pairs')
    print('Current bounds for u*a + v*b by (u,v)', BOUNDS)
    high = max(b for a, b in remaining)
    print(f'At b = {high} the remaining a values are', sorted(a for a, b in remaining if b == high))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generate', action='store_true', help='write new duals and pair lists')
    check(parser.parse_args().generate)
