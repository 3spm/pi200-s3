from pathlib import Path
p=Path('page4_uniform.py')
s=p.read_text().replace('def mandatory(t):','def mandatory(t,use_r):')
s=s.replace('    loss={}', '''    # Exact linked losses from the standalone proofs and linked.json.
    for i in [923,950,2458,2364]+([2343,2472] if use_r else []):
        sys.add((1<<i)^1)
    assert entry(200,23,1,4)==1
    assert not entry(200,23,8,4) and not entry(200,23,16,4)
    assert entry(201,21,1,4)==1 and not entry(201,21,1,28)
    assert [entry(201,23,1,h) for h in (1,2,4,8)]==[1,0,0,0]
    assert entry(200,24,1,16)==1
    if use_r:
        assert entry(200,21,1,8)==1 and entry(201,24,1,4)==1
        assert not entry(201,24,4,4) and not entry(201,24,8,4)
    loss={}''')
s=s.replace('[17,22,23,25,27,28,29,30,31]','[17,21,22,23,24,25,26,27,28,29,30,31]')
s=s.replace('not in (17,23,28)','not in (17,23,26,28)')
s=s.replace('            if s==23:', '''            if s==21:
                assert len(k)==len(v)==5
                cap=r-int(use_r)
            if s==23:''')
s=s.replace('                assert compose(v.reps,j)==[8,16]\\n                cap=r-1'.replace('\\\\n','\\n'), 'unused') if False else s
s=s.replace('''                assert compose(v.reps,j)==[8,16]
                cap=r-1''','''                assert compose(v.reps,j)==[8,16]
                cap=r-2
            if s==24:
                # The incoming line has bit 4, and parity 28 vanishes.
                # This is exactly membership in K, by naturality of k.
                assert len(v)==4 and len(k)==3
                assert v.boundaries==[57] and not dot(57,4)
                assert all(not dot(y,28) for y in compose(v.reps,k)+v.boundaries)
                assert Solver(k).contains(v.project(1))
                cap=r-2
            if s==26:
                assert len(k)==3 and Solver(k).contains(v.project(1))
                assert compose(v.reps,j)==[4]
                cap=r-1''')
s=s.replace('                cap=r-1\n            if s==28:', '                cap=r-1-int(use_r)\n            if s==28:')
s=s.replace('def main():','def main(use_r=False):').replace('loss=mandatory(t)','loss=mandatory(t,use_r)')
s=s.replace("    (CERT/'page4_uniform.json')","    result['primary_R']=use_r\n    (CERT/('page4_uniform_R.json' if use_r else 'page4_uniform.json'))").replace("if __name__=='__main__':main()","if __name__=='__main__':\n    main()\n    main(True)")
p.write_text(s)
