"""A stable lift with prescribed leading symbol S(196,23)[4]."""
from pathlib import Path
import stable209

if __name__=='__main__':
    stable209.run(Path(__file__).with_suffix('.hpp'))
