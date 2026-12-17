"""Use the same database accessors and optional archive argument as rp104."""
from pathlib import Path
src=(Path(__file__).resolve().parents[1]/'permanent'/'rp104.py').read_text().split("ss('S0')",1)[0]
exec(src)
