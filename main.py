"""Write one short letter to /output/entry.txt.

The letter is fixed text. The program reads nothing from the
network, the clock, or the environment except MAKEFUN_OUTPUT_DIR,
so two runs produce byte-identical output.
"""

import os
from pathlib import Path

LETTER = """Dear future me,

Last spring, a new hardware wallet sat unopened in its box for eleven months. My coins stayed on an exchange. Then withdrawals froze for one long weekend, and I checked my phone every hour, refreshing a balance I could not touch.

Nothing was lost. That is why I am writing. The scare cost me a weekend, not the money, and safety I postpone is not safety.

Open the boring box first. Do the ten dull minutes before the exciting ten seconds.

Yours,
me"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LETTER, encoding="utf-8")
    os.chmod(output_path, 0o644)
    print(f"Wrote {output_path} ({len(LETTER)} characters)")


if __name__ == "__main__":
    main()
