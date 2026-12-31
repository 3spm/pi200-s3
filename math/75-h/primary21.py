"""Verify the two primary R columns in the original basis."""
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Keep assertions enabled")
sys.path.insert(0, str(Path('math/75-h').resolve()))
import v23

def main():
    dim,r=v23.upper.compare()
    assert (dim[185,19],dim[200,21],dim[199,21])==(5,6,5)
    assert dim[184,19]==5
    assert all(r[185,19,j,k]==0 for j in range(dim[184,19]) for k in (0,4))
    assert [r[200,21,2,k] for k in range(6)]==[0,1,0,0,0,0]
    print('PASS primary R on L19[1,16] and the Y21[4] test on X21')

if __name__=='__main__':
    main()
