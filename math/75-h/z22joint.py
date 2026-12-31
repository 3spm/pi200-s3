"""Check the two obstructions on the filtration-22 symbol."""
from pathlib import Path
from tempfile import TemporaryDirectory
import h30sigma

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

def counts():
    from w import possibilities
    print('Checkpoint before theta = 0, 192 rows and 26 pairs')
    rows=list(possibilities(before_theta=True,details=True))
    pairs={r[0] for r in rows}
    reduced=[r for r in rows if r[6][2]=='I' or r[6][4]=='I']
    assert (len(rows),len(pairs),len(reduced))==(192,26,126)
    assert pairs-{r[0] for r in reduced}=={
        (24,4),(25,4),(27,3),(28,3),(30,2),(32,1),(33,0)}
    print("PASS conditional count for a nonzero obstruction, 19 pairs")
    rows=list(possibilities(details=True))
    pairs={r[0] for r in rows}
    reduced=[r for r in rows if r[6][2]=='I' or r[6][4]=='I']
    kept={r[0] for r in reduced}
    assert (len(rows),len(pairs),len(reduced),len(kept))==(120,22,78,16)
    assert pairs-kept=={(25,4),(27,3),(28,3),(30,2),(32,1),(33,0)}
    print('PASS current theta = 0 with a nonzero obstruction, 78 rows and 16 pairs, excluded',sorted(pairs-kept))


if __name__ == '__main__':
    counts()
    here=Path(__file__).resolve().parent
    # Use the Boolean arithmetic from the filtration-13 test.
    arithmetic=(here/'a28value13.hpp').read_text().split('// The scalar and Sq^1 sum')[0]
    assert arithmetic.count('assert(max_gap==9)')==1
    arithmetic=arithmetic.replace('assert(max_gap==9)','assert(max_gap==16)')+'}\n'
    with TemporaryDirectory() as name:
        path=Path(name)/'joint.hpp'
        path.write_text(f'#include "{here.parent}/66-hidden19/sigma_common.hpp"\n'
                        +arithmetic+f'#include "{here}/z22joint.hpp"\n')
        h30sigma.main(path)
