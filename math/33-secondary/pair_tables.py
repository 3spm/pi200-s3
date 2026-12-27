def tables(f, A):
    """Serialize Milnor multiplication, lifted products and left corrections."""
    basis = [w for row in A.base for w in row]
    print(A.M, len(basis), len(A.kl)+1, file=f)
    for row in A.base:
        print(len(row), file=f)
    print(0, *(d for _,_,d in A.kl), file=f)
    for w in basis:
        for v in basis:
            if A.deg[w]+A.deg[v] > A.M:
                break
            yy = A.ycomponent(w, v)
            print(A.mul(w, v), A.two.get((w,v), 0), len(yy),
                  *(a for u,mask in yy for a in (u+1,mask)), file=f)
        print(*(A.correction(w, u) if A.deg[w]+A.corr_deg(u) <= A.M else 0
                for u in range(-1, len(A.kl))), file=f)
