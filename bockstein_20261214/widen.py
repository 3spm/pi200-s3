"""Regenerate the wider primary strip from the local stage-35 checkpoint."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys

from inputs import BASE, CERT

SOURCE = BASE.parent / 'work'
DIR = BASE / 'primary'
WIDTH = 204
LAST = 48


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def widen():
    DIR.mkdir(exist_ok=True)
    seed = SOURCE / 'wide'
    for s in range(36):
        for template in ('rows{}.txt', 'dg{}.bin','sq{}.txt','stage{}.json'):
            path = seed / template.format(s)
            if path.is_file() and not (DIR/path.name).exists():
                (DIR/path.name).symlink_to(path)
    name = 'stage35.bin'
    path = seed/name
    assert digest(path) == '21a8682252da2e71c5eb4de7f8e1b7ef762983ca2c8850a67be830ae828e8f0c'
    if not (DIR/name).exists():
        shutil.copyfile(path, DIR/name)
    src = SOURCE/'src'
    subprocess.run(['clang++','-O3','-std=c++17','-mcpu=native', str(src/'compact.cpp'),
                    '-o',str(DIR/'compact')],check=True)
    first = next((f for f in range(36,LAST+1) if not (DIR/f'stage{f}.json').exists()), LAST+1)
    if first <= LAST:
        subprocess.run([sys.executable,'-B',str(src/'driver.py'),str(first),str(LAST),'4',str(WIDTH)],
                       cwd=DIR,check=True)
    sys.path.insert(0,str(SOURCE/'direct'))
    from match import match
    match(LAST,w=DIR)
    paths = [src / 'driver.py',src / 'compact.cpp', SOURCE/'direct/match.py']
    result = {'programs':{p.name:digest(p) for p in paths},
              'stages':[json.loads((DIR/f'stage{s}.json').read_text()) for s in range(35,LAST+1)]}
    (CERT/'wide.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__ == '__main__':
    widen()
