from pathlib import Path
import json
def data():
 p=Path(__file__).resolve().parents[2]/'bockstein_20261214/inputs/work/continuation/products/chart/S0.js'
 data=p.read_text()
 return json.JSONDecoder().raw_decode(data[data.index('{'):])[0]
def name(j,id):
 b=j['basis'][id]
 return ' '.join(j['gen_names'][f]+('^'+str(g) if g>1 else '') for f,g in zip(b[::2],b[1::2]))
if __name__=='__main__':
 j=data()
 for i,b in enumerate(j['bullets']):
  n,s=round(b['x']),round(b['y'])
  if (n in (131,137,138,139)and s in (5,6,7,8))or i in(3442,3541,3542): print(n,s,i,b['b'],'+'.join(name(j,b['i0']+a) for a in b['b']), j['prods'].get(str(i),[])[:4], b['l'])
