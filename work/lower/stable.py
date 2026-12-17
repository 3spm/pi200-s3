import collections,io,zipfile,json,hashlib,sys
from pathlib import Path
arc=Path(__file__).resolve().parent.parent/'sources'/'PI200_section217_certificate.zip'
assert hashlib.sha256(arc.read_bytes()).hexdigest()=='8ac629d40adc87a9c5b838ef6429101a1ea7125def43338801fc0d843ab1de51'
src=zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(arc).read('section202_input.zip')))
js=src.read('central/S0.js')
obj=json.loads(js.decode().split('=',1)[1].strip().rstrip(';'))
b=obj['bullets'];ads={d['i']:d for d in obj['diffs']};loc=collections.defaultdict(list)
def place(i):return (round(b[i]['x']),round(b[i]['y']))
for i,y in enumerate(b):loc[place(i)].append(i)
def name(i):
 d=b[i]; names=[]
 for j in d['b']:
  mon=obj['basis'][d['i0']+j]
  names.append(' '.join([obj['gen_names'][g]+('^'+str(e) if e>1 else '') for g,e in zip(mon[::2],mon[1::2])]))
 return ' + '.join(names)
def names(n,rule=lambda i:b[i]['l']==9000):
 return [(i,f,name(i))for f in range(110)for i in loc[n,f]if rule(i)]
if __name__=='__main__':
 for n in [71,126,135,167,183,191,195,196,197,198]:
  print(n,names(n))
