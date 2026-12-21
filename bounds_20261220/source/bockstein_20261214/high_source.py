"""Extract primary and secondary rows for the strip above filtration 35."""
import hashlib
import json
import subprocess
import sys
from inputs import BASE, ROOT, CERT
from source_data import make_data
from widen import LAST, DIR, WIDTH

OUT = CERT / 'wide_affine.json.gz'


def run():
    sys.path.insert(0,str(ROOT/'work/secondary'))
    from write import Algebra, Res, extract
    assert (CERT/'wide.json').is_file()
    algebra = ROOT/'continuation_build/power28.alg'
    source = ROOT/'work/thirdpage/hidden.cpp'
    binary = DIR/'hidden'
    subprocess.run(['clang++','-O3','-std=c++17',str(source),'-o',str(binary)],check=True)
    header = (25,LAST,166,WIDTH)
    res = Res(Algebra(28),*header).unstable(DIR)
    main = DIR/'extended.res'
    extract(res,main)
    sys.path.insert(0,str(ROOT/'work/thirdpage'))
    from kappa import Resolution
    previous = Resolution(ROOT/'work/prime2/wid35.res').d
    checked = 0
    for (n,s,i),terms in res.dx.items():
        if 25 < s <= 35:
            assert {g:v for g,v in previous[n,s,i].items() if g[0]>=166} == terms
            checked += 1
    print('Identical primary generator differentials in overlap',checked,flush=True)
    empty = DIR/'empty.txt'
    empty.write_text('')
    sec = DIR/'extended.json'
    subprocess.run([str(binary),str(algebra),str(main),'19',str(empty),str(sec)],check=True)
    files = (source,algebra,main,sec)
    receipt = dict(primary_header=header, primary_overlap=checked, secondary_width=19,
                   secondary_equations=len(json.loads(sec.read_text())),
                   hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files})
    print(receipt,flush=True)
    (CERT/'strip.json').write_text(json.dumps(receipt,indent=2)+'\n')
    make_data([main,sec],OUT)


if __name__ == '__main__':
    run()
