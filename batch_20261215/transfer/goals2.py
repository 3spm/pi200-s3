from extract import *
import extract,gzip
nu='numerical_upper_workspace/crossed_nu/high18/u_cnu18.json'
eta='numerical_upper_workspace/delta/ceta18/u_ceta18.json'
def testgoals(tag):
    if tag==nu:
        for i in [0,2,3]:
            for j in [0,1]:
                yield {(0,204,18,i,j)} ^ ({()} if i==3 else set())
    elif tag==eta:
        for i in [1,2]:
            yield {(0,202,20,i,j) for j in [1,3]} ^ ({()} if i==2 else set())
        for i in (2,5):yield {(0,202,21,i,3)} ^ ({()} if i==5 else set())
        for i in range(9):
            yield {(0,202,23,i,0)} ^ ({()} if i==6 else set())
    else:
        for i in range(3):
            yield {(0,202,20,i,j) for j in [1,3]}
        for j in [0,2]:
            yield {(0,204,18,0,j)}
        for i in range(4):
            yield {(0,202,23,i,0)}
if __name__=='__main__':
 extract.goals=testgoals
 with ZipFile(Path.home()/'Downloads/Pi200-work-log.zip')as z:
    for t,k in enumerate((nu,eta,O)):
        try:
            d=extract.extract(z.read(k),k)
            with gzip.open(here/f'tests{t}.json.gz','wt')as f:json.dump(d,f,separators=(',',':'))
        except Exception as e:print(str(e)[:250])
