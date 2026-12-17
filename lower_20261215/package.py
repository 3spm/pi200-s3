"""Build a deterministic offline lower-bound replay archive from this project."""
from pathlib import Path
import zipfile,hashlib,os
L=Path(__file__).resolve().parent
R=L.parent
W=R/'work'
items=set()
def add(p,files):
    for name in files.split():
        file=p/name
        assert file.is_file(),file
        items.add(file.relative_to(R))
add(L/'root/scale','order.md order.py order.json selection.py selection.json')
add(L/'comparison','scaleT.md')
add(L/'collective','scale61proof.md scale61proof.py scale61proof.json scale61proof.sh')
add(L/'bockstein','scale13.md scale13.py scale13.json')
add(L,'LIFTS.md LOWER.md REPLAY.md verify.py package.py inputs/Pi200-work-log.zip inputs/kervaire_database.zip inputs/independence.md shared/k42.json shared/detection.json')
add(L/'geometry','''x61.md order_full.md generator.py certify61.py certificate61.json anu.py anu.json
 zeta.md zeta.py zeta_lin.py zeta.sh zq.sh zeta.json build_order61.py order_gate.py
 order61.json replay61.sh replay_order61.py level16.md''')
add(L/'global','y_exact.md y_exact.py y_exact.log')
add(L/'collective','''k13check.py k13.json k13u.json k13q.txt k13.md
 extend.md extend.py extend.json extend19.sh extend19.md extend19.py extend19.json extend19eq.json''')
add(L/'bockstein','''cone_d2.py k42.md k42.py primary.py chart.py verify_matrices.py
 detect_W.sh detection.md detection.py build_moore.py build_product.py prod_low.cpp''')
for name in ('c4','detect_nu','detect_W'):
    add(L/'bockstein',' '.join(name+'.'+x for x in ['dims','cov','prod']))
add(L/'literature','''nu65.md nu65_facts.json check_nu65.py extend_eta.md extend_eta.json extend_eta.py
 right.md right.py right.json kD.md keta.md''')
add(L/'permanent','rp104.py rp104.md')
add(L/'root/core','replay.sh check.py certificate.json proof.md band.res cmp76.txt bar.prod bar.cov bar.dims')
add(L/'root/extend','threecells.py threecells.md threecells.json xor_rows.json')
add(R,'bockstein_20261214/inputs/work/continuation/products/chart/S0.js bockstein_20261214/R_comparison.md outputs/Pi200-work-log.md')
add(W,'src/compact.cpp src/products.cpp thirdpage/fastchoice.cpp sources/PI200_section217_certificate.zip lower/stable.py')
add(W/'baer','matrix.inc edge.inc test.inc trail.inc compare.cc ranks.py q198.res q198.ids q110.res q110.ids moore.cc buildY.py y170_20.res')
add(W/'secondary','sec.cpp write.py resolution.py milnor.py power28.alg power21.alg')
add(W,'differentials/tracks.md differentials/double-eta.md differentials/hidden.md differentials/leibniz.md differentials/right.md highvanish/comparison.md highvanish/omega2.md lower_ehp/seed.md lower_ehp/filtration.md lower_ehp/transfer.md lower_orderfour/criterion.md exponent/comparison.md exponent/README.md package/first.md crosscheck/filtered37.md crosscheck/moore-audit.md sources/c225/README.md')
add(W/'run','rows0-11.txt sq8.txt sq9.txt')
for k in range(21):
    add(W/'run',f'dg{k}.bin')
    if k>=12:add(W/'run',f'rows{k}.txt')
    if k<=18:add(W/'wide',f'dg{k}.bin')
out=R/'outputs/Pi200-lift-replay.zip'
tmp=out.with_suffix('.zip.partial')
checks=[]
def put(z,p,d):
    info=zipfile.ZipInfo(str(p),date_time=(2026,12,15,0,0,0))
    info.external_attr=(0o100755 if str(p).endswith('.sh')else 0o100644)<<16
    z.writestr(info,d,compress_type=zipfile.ZIP_DEFLATED,compresslevel=5)
with zipfile.ZipFile(tmp,'w') as z:
    for p in sorted(items):
        d=(R/p).read_bytes()
        if p.suffix in ('.py','.md','.json','.sh','.log','.txt','.cpp'):
            assert (b'sk-'+b'proj-') not in d,p
        checks.append(hashlib.sha256(d).hexdigest()+'  '+str(p))
        put(z,p,d)
    put(z,L.name+'/SHA256SUMS',('\n'.join(checks)+'\n').encode())
with zipfile.ZipFile(tmp)as z: assert z.testzip() is None
tmp.replace(out)
print(len(items),'files,',out.stat().st_size,'bytes, SHA256',hashlib.sha256(out.read_bytes()).hexdigest())
