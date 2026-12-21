"""Fourth differential on the second filtration-12 unit via the sigma cone."""
from pathlib import Path
from zipfile import ZipFile
import sys, json, gzip, tempfile
if not __debug__:raise SystemExit("Use assertions")
HERE=Path(__file__).resolve().parent
BASE=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else next(
 p for d in (HERE,*HERE.parents) for p in (d,d/'source')
 if (p/'batch_20261215/transfer/plane16check.py').is_file())
RC=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else BASE/'bockstein_20261214/left/r16.txt.c.gz'
sys.path.insert(0,str(BASE/'batch_20261215/transfer'))
from jumpcones import here, c, sec, coeffs, m, apply, kernel, rank
from verify import R, fixed
def verify(P,M,rc):
    r=R(m)
    rm=lambda n,s:fixed(r.mat(n,s))
    assert fixed(M[0,202,12])==[0,0,64]
    assert rm(202,12)==[0,2,0]
    assert fixed(M[0,201,13])==[0]*6
    rho=rm(201,15)
    assert rho==[276,40,256,0,256]
    assert rank(kernel(rho))==2 and apply(rho,8)==apply(rho,20)==0
    assert fixed(M[0,202,13][1:2])==[8]
    assert P.Q(194,14,8)==[20,0,0]
    assert P.project(8,201,15,20)==0
    print('PASS the third image of U(202,12)[2] vanishes after sigma-cone pinch')
    assert P.raw(8,201,13)[0]==[1,2,8,16,32] and P.dim[201,13]==6
    assert fixed(M[8,201,14])==[0]*7
    assert fixed(M[0,201,14])==[0,0,0,0,4,0,0]
    src=P.raw(8,201,16)[0]
    raw=P.raw(8,200,16)[0]
    assert src==[1,4,8,16,64,128] and P.dim[201,16]==5
    assert raw==[1,2,8,16,32,64] and P.dim[200,16]==4
    assert P.Q(193,15,8)==[0,0,4]
    assert P.project(8,200,16,8)==4 and P.project(8,200,16,4)==0
    assert rm(201,16)==[1,0,2,4,0]
    dat=json.loads(gzip.decompress(rc.read_bytes()))
    assert dat['window']==[8,172,10,27] and dat['free']==5108
    # Raw top bit 8 reads target index 3. The two bottom masks are 2 and 4.
    for i in (1,2):
        assert not any(v for d,n,s,a,j,k,v in dat['data']
                       if (d,n,s,a,j,k)==(8,193,16,i,3,0))
    print('PASS the raw bit 8 test on the fourth image at U(200,16)')
if __name__=='__main__':
    with ZipFile(here/'seven-inputs.zip') as a, ZipFile(here/'cells.zip') as b, tempfile.TemporaryDirectory() as name:
        class Join:
            def read(self,key):return b.read(key)
            def open(self,key):return (a if key in a.namelist() else b).open(key)
        sec.HERE=Path(name)
        P=c.Primary(Join())
    verify(P,coeffs(),RC)
