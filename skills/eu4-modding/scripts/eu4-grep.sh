#!/usr/bin/env bash
# eu4-grep.sh — search vanilla EU4 files for a pattern.
# Usage: eu4-grep.sh [-z] PATTERN
#   -z   also search inside DLC zips (dlc/*/*.zip) via zipgrep
# Base files are Windows-1252, so we use `grep -a` throughout.
set -uo pipefail

find_game() {
  if [[ -n "${EU4_DIR:-}" && -d "$EU4_DIR" ]]; then printf '%s\n' "$EU4_DIR"; return 0; fi
  local p
  for p in \
    "$HOME/.steam/steam/steamapps/common/Europa Universalis IV" \
    "$HOME/.local/share/Steam/steamapps/common/Europa Universalis IV" \
    "/media/mitchell/Data/SteamLibrary/steamapps/common/Europa Universalis IV"; do
    [[ -d "$p" ]] && { printf '%s\n' "$p"; return 0; }
  done
  echo "eu4-grep: EU4 install not found; set EU4_DIR." >&2
  return 1
}

zip_mode=0
if [[ "${1:-}" == "-z" ]]; then zip_mode=1; shift; fi
if [[ $# -lt 1 ]]; then
  echo "usage: eu4-grep.sh [-z] PATTERN" >&2; exit 2
fi
pattern="$1"

GAME="$(find_game)" || exit 1

roots=(common history events decisions missions)
paths=()
for r in "${roots[@]}"; do paths+=("$GAME/$r"); done
grep -rina --color=never -- "$pattern" "${paths[@]}" 2>/dev/null

if [[ $zip_mode -eq 1 ]]; then
  for z in "$GAME"/dlc/*/*.zip; do
    [[ -e "$z" ]] || continue
    zipgrep -i "$pattern" "$z" 2>/dev/null | sed "s#^#${z##*/}: #"
  done
fi
exit 0
