"""Compatible Moore obstruction tests for the stable ninth source."""
from pathlib import Path
from tempfile import TemporaryDirectory
import moore

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        p = Path(tmp) / "input"
        moore.write(p)
        moore.st.run(p, Path(__file__).with_suffix(".hpp"),
                     stems=moore.stems, grades=moore.grades, widths=moore.widths,
                     max_gap=len(moore.widths), extended=True)
