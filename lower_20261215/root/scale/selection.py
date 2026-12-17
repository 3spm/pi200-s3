"""Uniform rank test for the shifted fiber and the two degree-200 outputs.

Masks describe F2 vectors with the first coordinate at bit zero. The input
subspaces for the rank test are justified in collective/scale61proof.md.
This checks finite consequences, not the geometric hypotheses of that proof.
"""
from pathlib import Path
import json
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions.")
L = Path(__file__).resolve().parents[2]

def read(name):
    return json.loads((L/name).read_text())

def apply(cols, x):
    assert 0 <= x < 1 << len(cols)
    value = 0
    while x:
        j = x.bit_length()-1
        value ^= cols[j]
        x ^= 1 << j
    return value

def reduce_pair(image, vector, pivots):
    while image:
        bit = image.bit_length()-1
        if bit not in pivots:
            pivots[bit] = (image,vector)
            return None
        a,b = pivots[bit]
        image ^= a
        vector ^= b
    return vector

def basis(vectors):
    pivots = {}
    for v in vectors:
        reduce_pair(v,v,pivots)
    return sorted(a for a,_ in pivots.values())

def rank(vectors):
    return len(basis(vectors))

def obstruction_space(H, targets, earlier_H_boundaries, removable):
    """Return R = targets intersect H^{-1}(earlier_H_boundaries) and its
    dimension after quotient by removable. Targets may be an overestimate,
    earlier_H_boundaries a superset, removable a certified subspace.
    """
    pivots = {}
    for b in earlier_H_boundaries:
        reduce_pair(b,0,pivots)
    restricted = []
    for v in basis(targets):
        z = reduce_pair(apply(H,v),v,pivots)
        if z:
            restricted.append(z)
    R = basis(restricted)
    return R, rank(R + list(removable)) - rank(removable)

def check():
    f = read("collective/scale61proof.json")
    older = read("shared/detection.json")
    new = read("bockstein/scale13.json")
    # At G(60,12) the basis projects to w, 0. The second vector is row 367.
    assert f['q']['60,12'] == f['q']['61,12'] == f['h0']['61,8'] == [0]
    assert f['shifted_fiber_h0_w']==379 and f['milnor_367_to_379']==0
    assert f['shifted_fiber_61_10']==f['shifted_fiber_61_11_d2']==0
    assert [58,6,4,334,367] in f['moore']
    # The target w doubles to 379. The image of 367 is removable by 334
    # if present, and needs no correction if already a boundary.
    R, cost = obstruction_space([1,0],[1,2],[],[2])
    assert (R,cost)==([2],0)
    # Check every possible value in R and both page-four statuses for 367.
    cases = []
    for y, present in product((0,2),(False,True)):
        boundary = [] if present else [2]
        correction = 2 if present else 0
        choices = [u for u in (0,1) if rank(boundary+[y^(correction*u)])==rank(boundary)]
        assert choices
        cases.append([y,present,choices[0]])
    assert f['q']['60,13']==f['q']['60,14']==[1]
    assert [57,8,5,342,397] in f['moore']
    assert new['U201_through_filtration_11']==[0]*12
    assert older['U200_11_times_2']==[0]
    assert new['by_pinch_for_bottom_1_or_3']=={'h_1^2 h_6':0,'h_2 h_5^2':1}
    top = new['U135_10_top_corrections']
    by_source = new['raw_matrices_by_bottom_masks_1_2_3']
    # Both compatible bottom masks, four top masks, and either kernel term.
    tested = 0
    outputs = set()
    for shape,b,t,k in product(('nu','W'),(1,3),range(4),range(2)):
        left = by_source[shape][b-1]
        out = apply(left,1+2*k) ^ apply(top['h_2 h_5^2'],t)
        if k:
            out ^= apply(top['h_1^2 h_6'],t)
        outputs.add(out)
        tested += 1
    assert outputs=={1}
    C12 = [older['detected_mask']]
    C13 = sorted(outputs)
    D12 = older['U200_11_times_2']
    D13 = new['U199_12_eta']
    # The two filtrations are separate quotients. There is no assumption
    # on how the filtration-twelve element lifts into filtration thirteen.
    increments = [rank(D+C)-rank(D) for D,C in [(D12,C12),(D13,C13)]]
    assert increments==[1,1] and D13==[32,0]
    total = 1+sum(increments)  # the prior high split element
    return {
        "fiber_target_basis":["lift of w","image of 367"],
        "fiber_H_to_379":[1,0],
        "allowed_obstruction_basis":R,
        "rank_after_selection":cost,
        "cases_raw_mask_367_present_use_334":cases,
        "product_cases_including_both_cones":tested,
        "filtrations_12_13_masks":[C12,C13],
        "double_subspace_bounds":[D12,D13],
        "independent_residues_by_filtration":increments,
        "lower_bounds_given_the_proof":{"a":total,"b":0,"a+b":total,"a+2b":total,"a+3b":total}
    }

if __name__=="__main__":
    print(json.dumps(check(),indent=2))
