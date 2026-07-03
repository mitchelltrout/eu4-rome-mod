#!/usr/bin/env bash
#
# package-mod.sh - build the shareable "Two Romes" mod zip for multiplayer.
#
# Produces dist/two_romes-v<VERSION>.zip containing:
#   two_romes.mod        (launcher descriptor, path="mod/two_romes")
#   two_romes/           (the mod folder: descriptor.mod + all content + flags)
#   INSTALL.txt          (player-facing install + MP-start instructions)
#
# Both players extract the SAME zip into their EU4 user "mod" directory so the
# game computes an identical checksum (required to start a multiplayer game).
#
# Usage: ./scripts/package-mod.sh
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MOD_SRC="$ROOT/mod/two_romes"
MOD_FILE="$ROOT/mod/two_romes.mod"
DIST="$ROOT/dist"

# --- version from descriptor.mod --------------------------------------------
VERSION="$(sed -n 's/^version="\(.*\)"/\1/p' "$MOD_SRC/descriptor.mod")"
[ -n "$VERSION" ] || { echo "ERROR: could not read version from descriptor.mod" >&2; exit 1; }

# --- guard: the flags are git-ignored, so a fresh checkout can be missing them.
#     Shipping without them yields a broken mod AND a checksum mismatch. ------
FLAG_COUNT="$(ls "$MOD_SRC"/gfx/flags/*.tga 2>/dev/null | wc -l)"
EXPECTED_FLAGS=12
if [ "$FLAG_COUNT" -lt "$EXPECTED_FLAGS" ]; then
	echo "ERROR: only $FLAG_COUNT/$EXPECTED_FLAGS flag .tga files present in gfx/flags/." >&2
	echo "       Flags are git-ignored; regenerate them before packaging (see plans)." >&2
	exit 1
fi

# --- guard: required content dirs -------------------------------------------
for d in common history decisions missions localisation; do
	[ -d "$MOD_SRC/$d" ] || { echo "ERROR: missing mod/two_romes/$d" >&2; exit 1; }
done
[ -f "$MOD_SRC/descriptor.mod" ] || { echo "ERROR: missing descriptor.mod" >&2; exit 1; }
[ -f "$MOD_FILE" ] || { echo "ERROR: missing mod/two_romes.mod launcher file" >&2; exit 1; }

# --- stage ------------------------------------------------------------------
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
cp "$MOD_FILE" "$STAGE/two_romes.mod"
cp -r "$MOD_SRC" "$STAGE/two_romes"
# drop any dev cruft that must not affect the checksum
rm -rf "$STAGE/two_romes/.superpowers" 2>/dev/null || true
find "$STAGE" -name '.DS_Store' -delete 2>/dev/null || true

cat > "$STAGE/INSTALL.txt" <<'TXT'
Two Romes - EU4 co-op flavor mod (v__VERSION__)
Target game: Europa Universalis IV v1.37.5.0 (Inca)

BOTH PLAYERS must install from THIS SAME ZIP so the game checksums match.

INSTALL
  1. Fully close the EU4 launcher and game.
  2. Find your EU4 user directory:
       Linux:   ~/.local/share/Paradox Interactive/Europa Universalis IV/
       Windows: Documents\Paradox Interactive\Europa Universalis IV\
       macOS:   ~/Documents/Paradox Interactive/Europa Universalis IV/
  3. Extract this zip so that these land in the "mod" subfolder of that directory:
       .../Europa Universalis IV/mod/two_romes.mod
       .../Europa Universalis IV/mod/two_romes/     (folder)
  4. Launch EU4. In the launcher: Mods -> enable "Two Romes" (add to a playset).
  5. Play.

START THE MULTIPLAYER GAME
  - Host: Multiplayer -> host, ensure the "Two Romes" playset is active.
  - Both players must show the SAME checksum in the launcher / main-menu corner.
    If they differ, you do not have identical files - re-extract this exact zip.
  - This mod is not designed for Ironman/achievements.
  - Mitchell plays Maxima Caesariensis (Londinium); Steve plays Batavia (Holland).

VERIFY YOU HAVE THE SAME ZIP (optional)
  Compare the sha256 printed by the packager for this file; both players' zips
  must match.
TXT
sed -i "s/__VERSION__/$VERSION/" "$STAGE/INSTALL.txt"

# --- zip --------------------------------------------------------------------
mkdir -p "$DIST"
OUT="$DIST/two_romes-v$VERSION.zip"
rm -f "$OUT"
( cd "$STAGE" && zip -r -X -q "$OUT" two_romes.mod two_romes INSTALL.txt )

echo "Built: $OUT"
echo "  size:   $(du -h "$OUT" | cut -f1)"
echo "  files:  $(unzip -l "$OUT" | tail -1 | awk '{print $2}')"
echo "  flags:  $FLAG_COUNT bundled"
echo "  sha256: $(sha256sum "$OUT" | cut -d' ' -f1)"
echo ""
echo "Share this exact zip with the other player; both must use it verbatim."
