"""Check primary J on the terminal image with the equations used in section 73."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "60-targets15"))
import upper


def main():
    source = (here.parent / "73-doubles" / "left.cc").read_text()
    assert source.count("grade=34;") == 1
    source = source.replace("grade=34;", "grade=35;")
    head, tail = source.split("    expect(198,28,1,4,8);")
    assert "squares(i,d)" in head and "squares(i,d)" not in tail
    with TemporaryDirectory() as td:
        src, alg, exe, cc = (Path(td)/n for n in ("res", "tables", "left", "left.cc"))
        cc.write_text(head + """
    assert(loc[34][199].size()==7);
    assert(loc[35][200].size()==7);
    expect(199,34,2,4,40);
    expect(199,34,16,32);
    assert(loc[29][199].size()==4 && loc[32][199].size()==4);
    expect(199,29,1,0);
    expect(199,29,2,32);
    expect(199,29,4,64);
    expect(199,29,8,0);
    expect(199,32,2,0,224);
    expect(199,32,4,64);
    assert(loc[36][201].size()==5);
    expect(200,35,4,0);
    expect(200,35,16,16);
    assert(loc[32][198].size()==5 && loc[33][198].size()==7);
    assert(loc[33][199].size()==6);
    expect(198,32,1,8);
    expect(198,32,2,4,40);
    expect(198,32,4,8);
    expect(198,32,8,0);
    expect(198,32,16,32);
    for (I i=0;i<7;++i) expect(198,33,1u<<i,i==2?32:0,95);
}
""")
        upper.resolution(src)
        upper.comparison.powers(alg, upper.Algebra(12))
        subprocess.run(["c++", "-std=c++17", "-O3", "-I", upper.comparison.data / "baer",
                        cc, "-o", exe], check=True)
        subprocess.run([exe, alg, src], check=True)
    print("PASS ker J at T32 and the J test at T33")
    print("PASS terminal J on Y34[2,16] is 4 modulo <8,32> and 32")
    print("PASS J on Y29 has kernel 1,8 and J on Y32[6] is supported on 32,64,128")
    print("PASS terminal J on X35[4,16] is 0 and 16")


if __name__ == "__main__":
    main()
