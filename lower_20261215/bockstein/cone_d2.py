import os
from pathlib import Path
from zipfile import ZipFile
import sqlite3
def pull(file):
 with ZipFile(os.environ.get('PI200_LIN',Path.home()/'Downloads/kervaire_database.zip')) as z:
  raw=z.read('kervaire/'+file)
 db=sqlite3.connect(':memory:')
 if hasattr(db,'deserialize'): db.deserialize(raw)
 else:
  from tempfile import TemporaryDirectory
  with TemporaryDirectory(dir=Path(__file__).resolve().parent)as tmp:
   path=Path(tmp)/'input.db'
   path.write_bytes(raw)
   sqlite3.connect(str(path)).backup(db)
 return db
if __name__=='__main__':
 db=pull('Cnu_AdamsSS_t200.db')
 for tab in ['Cnu_AdamsE2_basis','Cnu_AdamsE2_ss']:
  for x in db.execute("select * from "+tab+" where t-s in (68,69) and s<=6 order by s,t"):print(x)
