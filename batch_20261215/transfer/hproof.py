from goals2 import *
def hgoals(tag):
    for a in [7,9]:
        for d,ell in [(0,5),(1,8)]:
            for j in range(ell):yield {(d,189,16,i,j) for i in (2,a)}
if __name__=='__main__':
 extract.goals=hgoals
 with ZipFile(Path.home()/'Downloads/Pi200-work-log.zip')as z:
    d=extract.extract(z.read(O),O)
    with gzip.open(here/'tests3.json.gz','wt')as f:json.dump(d,f,separators=(',',':'))
