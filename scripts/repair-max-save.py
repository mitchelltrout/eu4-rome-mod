#!/usr/bin/env python3
"""repair-max-save.py - rescue Two Romes saves broken by the old MAX country tag.

Two Romes v0.1.0 shipped Maxima Caesariensis under the tag MAX. MAX is a
reserved token in EU4's save parser, so any save written while that nation was
still alive contains `MAX={ ... }` blocks the game cannot read back. The save
plays fine in-session and then fails to load, which reads to the player as a
corrupted save.

v0.1.1 renames the tag to MXC. This script rewrites the same rename into an
existing save so a campaign can be continued instead of restarted.

Usage:
    python3 repair-max-save.py SAVE.eu4 [SAVE2.eu4 ...]

Writes <name>_repaired.eu4 beside each input and leaves the original alone.
Requires the v0.1.1 (or later) mod to be enabled when loading the result.
"""

import re
import sys
import zipfile
from pathlib import Path

# MAX when it stands alone as a token (`MAX={`, `"MAX"`, `{MAX }`, ` MAX `), and
# MAX_ideas, the one compound key the mod renamed alongside the tag. A save
# stores the country's national ideas by set name, under active_idea_groups, so
# a save left saying `MAX_ideas=5` points at an idea set v0.1.1 no longer
# defines - the campaign loads, then the game crashes on opening the ideas tab.
# The lookarounds keep player-typed names like "MAXIMUS" and "Maxima" intact,
# and leave any other MAX_* token alone rather than renaming it blind.
TOKEN = re.compile(rb"(?<![A-Za-z0-9_])MAX(_ideas)?(?![A-Za-z0-9_])")


def _rename(match: re.Match) -> bytes:
    return b"MXC" + (match.group(1) or b"")


def repair_bytes(data: bytes) -> tuple[bytes, int]:
    """Return the rewritten bytes and how many tokens were replaced."""
    fixed, count = TOKEN.subn(_rename, data)
    return fixed, count


def repair_zip(src: Path, dst: Path) -> int:
    """Rewrite a compressed .eu4, preserving member order and names."""
    total = 0
    with zipfile.ZipFile(src) as zin:
        infos = zin.infolist()
        with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
            for info in infos:
                fixed, count = repair_bytes(zin.read(info.filename))
                total += count
                zout.writestr(info.filename, fixed)
    return total


def repair_plain(src: Path, dst: Path) -> int:
    """Rewrite an uncompressed .eu4 (autosaves are often plain text)."""
    fixed, count = repair_bytes(src.read_bytes())
    dst.write_bytes(fixed)
    return count


def repair(path: Path) -> bool:
    if not path.is_file():
        print(f"  !! not a file: {path}")
        return False

    dst = path.with_name(f"{path.stem}_repaired{path.suffix}")
    if zipfile.is_zipfile(path):
        count = repair_zip(path, dst)
        kind = "compressed"
    else:
        count = repair_plain(path, dst)
        kind = "plain-text"

    if count == 0:
        # Nothing to do: either already repaired, or written after the nation
        # had already formed Britannia and MAX had stopped appearing.
        dst.unlink()
        print(f"  -- {path.name}: no MAX tokens ({kind}); left alone")
        return False

    print(f"  ok {path.name}: {count} tokens rewritten ({kind}) -> {dst.name}")
    return True


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2

    print("Repairing Two Romes saves (MAX -> MXC)")
    repaired = sum(repair(Path(a)) for a in argv)
    print(f"\n{repaired} save(s) repaired.")
    print("Load them with Two Romes v0.1.1 or later enabled.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
