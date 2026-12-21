"""Read only the indicated tables from the Lin–Wang–Xu archive."""
from pathlib import Path
from zipfile import ZipFile
from functools import cache
import re,sys,sqlite3
folder=Path(__file__).resolve().parent
Z=ZipFile(folder.parents[1]/'source/lower_20261215/inputs/kervaire_database.zip')
supp=ZipFile(folder/'moore2.zip')
@cache
def db(tag):
 archive=ZipFile(folder/'eta.zip') if tag=='cofseq_S0__Ceta__S0' else supp if 'C2_C2' in tag else Z
 files=[p for p in archive.namelist() if re.fullmatch('kervaire/'+re.escape(tag)+r'(?:_t\d+)?\.db',p)]
 assert len(files)==1
 d=sqlite3.connect(':memory:');d.deserialize(archive.read(files[0]));return d
def ss(n,k,a='ss',cols='s,base,diff,level',st='1'):
 return list(db(n+'_AdamsSS').execute(f'select {cols} from {n}_AdamsE2_{a} where t-s=? and {st} order by id' if a!='relations' else f'select {cols} from {n}_AdamsE2_{a} where t-s=? and {st}',(k,)))
def candidates(n,k,b=0):
 return sorted((s,x)for s,x,d,l in ss(n,k) if s>=b and l>=9000 and d is None)
def survives(n,k,s,x):
 assert (s,x,None,9000) in ss(n,k)
 assert not [(f,r) for f,r,d,l in ss(n,k+1) if l>9000 and d is None and f+10000-l<=s]
def basis(n,k,s):return [x for x, in ss(n,k,'basis','mon',f's={s}')]
def cof(z,i,k):
 tag='cofseq_'+z
 return set(db(tag).execute('select s,base,diff,level from '+tag+' where iC=? and t-s=?',(i,k)))
def pin(z,j):
 return db('map_AdamsSS_'+z).execute('select map from map_AdamsE2_'+z+' where id=?',(j,)).fetchone()[0]
S='S0';M='C2';Y='C2_Ceta';Mo='S0__C2__S0';Et='S0__Ceta__S0'
