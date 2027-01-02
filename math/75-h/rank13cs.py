"""Transport the section 72 lift by two nu markers. Run from the repository root."""
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
base = Path("math/75-h").resolve()


def prefix():
    # Same columns, order, algebra and gauge as sections 69 and 72.
    # Only degrees <= 13 of the gauge and <= 14 of the equations are needed.
    d = runpy.run_path(str(base.parent/"69-incoming/replay.py"))
    run = d["run"]

    def direct(path, check, **kwargs):
        with TemporaryDirectory() as td:
            tmp = Path(td)
            old = base.parent/"33-secondary"
            text = (old/"test.cpp").read_text()
            assert text.count("s.solve(true,l);") == 1
            text = text.replace("    c.run();", "    c.start();").replace("s.solve(true,l);", "")
            (tmp/"test.cpp").write_text("#define RANK13_PREFIX\n"+text)
            for f in old.glob("*.hpp"):
                (tmp/f.name).write_bytes(f.read_bytes())
            run.__globals__["source"] = tmp
            kwargs.update(widths=(13,11,3,2,1,0), stage_equations=None)
            run(path, check, **kwargs)
    d["main"].__globals__["run"] = direct
    d["main"](here/"rank13cs.hpp")


def marked(tmp, *, export=True):
    # Retain the common signed placement and both copies of its ordinary matrix.
    def patch(text, old, new, count=1):
        assert text.count(old)==count, old
        return text.replace(old, new)

    hdr = (base/"erexport.hpp").read_text()
    hdr = patch(hdr,"21,10,8,6,5,4,3,2,0","21,14,12,10,8,6,4,2,0")
    hdr = patch(hdr,"a.s<12","a.s<9",2)
    hdr = patch(hdr,"b.s>24","b.s>20",2)
    hdr = patch(hdr,"192","182",4)
    hdr += """
void rank13ambiguity(const Computation& c){
    for(int x:P.group[205][13])for(int j:{2,3})assert(!order.height[x][P.index(204,15,j)]);
    int z=P.index(201,13,5);
    for(int y:P.group[201][14])assert(!order.height[z][y]);
    for(int s=14;s<=20;s++)for(int y:P.group[200][s])assert(!order.height[z][y]);
    cout<<"PASS ambiguity on both nu markers and ordinary Z13[32] through 20"<<endl;
}
"""
    (tmp/"rank13export.hpp").write_text(hdr)
    path = base/"erjoint.py"
    src = path.read_text().split("if __name__")[0]
    src = patch(src,"check_cone(c);thetab(c);erinput(c);pureconnect(c);erexport(c);","rank13ambiguity(c);erexport(c);")
    src = patch(src,"{here}/erexport.hpp","{tmp}/rank13export.hpp")
    src = patch(src,"(14,24)","(11,20)")
    src = patch(src,"(192,204)","(182,204)")
    src = patch(src,"11,10,8,6,5,4,3,2,1","15,14,12,10,8,6,4,2,1")
    src = patch(src,"assert len(cells)==1255","assert len(cells)==1793")
    src = patch(src,"r.push_back(ring.variable(77,k));",
                "r.push_back(k?ring.variable(77,k):Id(0));")
    src = patch(src,"{here}/erjoint.hpp","{out}/rank13cs.hpp")
    env = {"__file__":str(path),"out":here}
    exec(compile(src,str(path),"exec"),env)
    if export:
        env["ordinary"](tmp)
    env["marked"](tmp)


if __name__=="__main__":
    if sys.argv[1:]==["prefix"]:
        sys.argv[1:]=[]
        prefix()
    elif sys.argv[1:]==["marked"]:
        with TemporaryDirectory() as td:
            marked(Path(td))
    else:
        assert not sys.argv[1:]
        for block in ("prefix","marked"):
            subprocess.run([sys.executable,"-B",__file__,block], check=True)
