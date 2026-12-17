"""Check the filtration-12 z lift through Ceta in Lin's stable data."""
import json, os, sqlite3, sys, zipfile
from pathlib import Path
if not __debug__:
    raise RuntimeError('Enable Python assertions')
here=Path(__file__).resolve().parent
def available(p):
    if not p.is_file():return False
    with zipfile.ZipFile(p) as z:
        return 'kervaire/Ceta_AdamsSS_t200.db' in z.namelist()
if len(sys.argv)>1:
    path=Path(sys.argv[1])
else:
    path=next(p for p in [Path(os.environ.get('PI200_LIN','')),here.parent/'inputs/kervaire_database.zip',
                           Path.home()/'Downloads/kervaire_database.zip'] if available(p))
with zipfile.ZipFile(path) as z:
    def read(name,k,s):
        conn=sqlite3.connect(':memory:')
        conn.deserialize(z.read('kervaire/'+name+'_AdamsSS_t'+('261' if name=='S0' else '200')+'.db'))
        def rows(obj,fields,where):
            return list(conn.execute(f'select {fields} from {name}_AdamsE2_{obj} where {where} order by id'))
        pos=f't-s={k} and s={s}'
        assert not rows('ss','base',f't-s={k+1} and s<={s-2} and level>9000 and diff is null')
        basis=[x for x, in rows('basis','mon',pos)]
        level=rows('ss','base,diff,level',pos)
        if name=='S0':
            assert dict(rows('generators','id,name','id in (18,40)'))=={18:'h_5',40:'Pj'}
            assert rows('ss','s,base,level','t-s=68 and s>=13 and level>=9000 and diff is null')==[(13,'1',9000)]
            assert rows('basis','mon','t-s=68 and s=13')[1][0]=='0,5,107,1'
            assert not rows('ss','base','t-s=69 and s<=11 and level>9000 and diff is null')
            assert dict(rows('generators','id,name','id in (0,2,8,17,101,107)'))=={
                0:'h_0',2:'h_2',8:'d_0',17:'i',101:'Mg',107:'x_{68,8}'}
            for rel in ('2,1,40,1;0,1,8,1,17,1','8,1,17,1,18,1;0,1,2,1,101,1;0,4,107,1',
                        '0,2,2,1,101,1'):
                assert conn.execute('select rel from S0_AdamsE2_relations where rel=?',(rel,)).fetchone()
        else:
            assert rows('generators','t-s,s,cell,cell_coeff','id=22')==[(36,11,2,'40,1')]
        conn.close()
        return basis,level
    cone,cone_levels=read('Ceta',67,12)
    sphere,sphere_levels=read('S0',65,12)
assert cone==['18,1,22','0,1,101,1,1','0,3,106,1,0']
assert sphere==['18,1,40,1','0,2,101,1']
assert ('0',None,9000) in cone_levels and ('0',None,9000) in sphere_levels
print(json.dumps({'Ceta_67_12':cone[0],'module_generator_22_pinch':'40,1','sphere_65_12':sphere[0],
                  'both_levels':9000,'possible_unresolved_incoming':0,
                  'conclusion':'z detected by h5 Pj with eta z = 0'},indent=1))
