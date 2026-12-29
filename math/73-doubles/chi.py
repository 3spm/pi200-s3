"""Extend the grade-21 test to two additional top inputs."""
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent


def main():
    previous = runpy.run_path(str(here.parent / '67-chi/replay.py'))
    driver = previous['driver']
    run = driver['run']

    def check(path, header, **kw):
        assert header == here.parent / '67-chi/check.hpp'
        return run(path, here / 'chi.hpp', **kw)

    driver['run'] = check
    previous['main']()


if __name__ == '__main__':
    main()
