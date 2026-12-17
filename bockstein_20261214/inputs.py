"""Extract the necessary archive members, checking their archived hashes."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent
ROOT = BASE / 'inputs'
CERT = BASE / 'certificates'
HOME_ZIP = Path.home() / 'Downloads/Pi200-work-log.zip'
SNAPSHOT = 'bockstein_workspace/next/beta_homology/'
PROMOTED = 'higher_comparison_workspace/computation/promoted431/'


def fetch(archive, paths):
    manifest = {line[66:]: line[:64] for line in archive.read('SHA256SUMS').decode().splitlines()}
    for name in sorted(set(paths)):
        path = ROOT / name
        if not path.resolve().is_relative_to(ROOT) or name not in manifest:
            raise ValueError(name)
        if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == manifest[name]:
            continue
        data = archive.read(name)
        if hashlib.sha256(data).hexdigest() != manifest[name]:
            raise ValueError('Input hash mismatch ' + name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def required(z):
    source = json.loads(z.read(SNAPSHOT + 'beta_homology_raw.json'))
    files = ['work/' + p for p in source['input_sha256']]
    files += [SNAPSHOT + 'beta_homology_' + n + '.json' for n in ('raw', 'result')]
    files += ['work/' + n for n in ('continuation/three_cell/joint.py',
              'continuation/three_cell/probe.py', 'sub60/operations/common.py',
              'thirdpage/kappa.py', 'secondary/milnor.py','baer/ranks.py',
              'sub60/audit/current_budget.json', 'differentials/hidden.md',
              'global_rank_20261214/filtration9/source_vanishing_supplement.json')]
    files += [PROMOTED + n + '.json' for n in ('point', 'relations','necessary_point_replay')]
    files += ['bockstein_workspace/primary/beta3_exhaustive_ranges.json',
              'bockstein_workspace/moore/updated_doubling_certificate.json',
              'outputs/Pi200-work-log.md', 'higher_comparison_workspace/computation/length_credit.json']
    return files


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--zip', type=Path, default=HOME_ZIP)
    parser.add_argument('extra', nargs='*')
    args = parser.parse_args()
    with ZipFile(args.zip) as z:
        paths = required(z) + args.extra
        fetch(z, paths)
        print('Verified', len(set(paths)), 'inputs,', sum(z.getinfo(p).file_size for p in set(paths)), 'bytes')
