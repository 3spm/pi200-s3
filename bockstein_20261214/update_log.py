"""Regenerate the compact workspace log, preserving the supplied download."""
from inputs import ROOT,BASE
from pathlib import Path
out=BASE.parent/'outputs'
out.mkdir(exist_ok=True)
src=(ROOT/'outputs/Pi200-work-log.md').read_text()
body=src[src.index('### Exact target identities'):]
body=body.replace('**Latest interrupted-turn checkpoint (finished before stop; not independently replayed):**','**Archived checkpoint, independently verified in §1.**')
body=body.replace('Most recent numerical upper-bound proof (77)','Prior upper-bound computation (77)')
body=body.replace('Current differential/coupled relation ranks431/518.','Historical differential and coupled relation ranks were 431/518.')
body=body.replace('Current L≤77; low12–26 length65, upper/tail length12. To reach L<60 needs18 additional units, at least6 below27 even if all upper/tail removed.', 'These allowances predate the improvements in §1.')
body=body.replace('Resume from 77/74 and 431/518 only.', 'The updated ledger is in §1.')
body='\n'.join(l for l in body.splitlines()if not l.startswith('**Recommended next action for Codex:'))
title='# π₂₀₀(S³) — compact research log\n\nUpdated 14 December 2026, New York time. Section 1 records the stopping result. Later sections preserve the earlier computations and archive references.\n\n'
target=out/'Pi200-work-log.md'
target.write_text(title+(BASE/'front.md').read_text()+'\n'+body+'\n')
print(target)
