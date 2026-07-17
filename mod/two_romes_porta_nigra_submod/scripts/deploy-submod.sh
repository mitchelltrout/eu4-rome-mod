#!/usr/bin/env bash
# Deploy the "Two Romes - Porta Nigra 3D" submod for local EU4 testing.
#
# What it does:
#   1. Symlinks this submod folder into the Paradox mod directory.
#   2. Writes a launcher .mod pointer file for it, with a dependency on the
#      base "Two Romes (A Co-op Scenario)" mod so it always loads after and
#      overrides it.
#
# Safety: this script ONLY ever creates/rewrites the two paths that belong
# to THIS submod (two_romes_porta_nigra_submod symlink + .mod file). It
# never touches the base mod's `two_romes` symlink, `two_romes.mod`, any
# `ugc_*.mod` file, or anything else already in the Paradox mod directory.
# Safe to re-run (idempotent) -- re-running just rewrites this submod's own
# two files to the same content.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SUBMOD_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

SUBMOD_NAME="two_romes_porta_nigra_submod"
PARADOX_MOD_DIR="$HOME/.local/share/Paradox Interactive/Europa Universalis IV/mod"

SYMLINK_PATH="$PARADOX_MOD_DIR/$SUBMOD_NAME"
MOD_FILE_PATH="$PARADOX_MOD_DIR/$SUBMOD_NAME.mod"

# Pre-existing base-mod entries this script must never touch, for reference only.
BASE_SYMLINK="$PARADOX_MOD_DIR/two_romes"
BASE_MOD_FILE="$PARADOX_MOD_DIR/two_romes.mod"

echo "==> Deploying '$SUBMOD_NAME' from $SUBMOD_DIR"

mkdir -p "$PARADOX_MOD_DIR"

# --- symlink: submod folder -> Paradox mod dir -------------------------------
if [ -L "$SYMLINK_PATH" ]; then
    CURRENT_TARGET="$(readlink -f "$SYMLINK_PATH" || true)"
    if [ "$CURRENT_TARGET" = "$SUBMOD_DIR" ]; then
        echo "OK    symlink already correct: $SYMLINK_PATH -> $SUBMOD_DIR"
    else
        echo "ERROR $SYMLINK_PATH is a symlink to '$CURRENT_TARGET', not '$SUBMOD_DIR'." >&2
        echo "      Refusing to overwrite -- remove it manually first if you want to redeploy." >&2
        exit 1
    fi
elif [ -e "$SYMLINK_PATH" ]; then
    echo "ERROR $SYMLINK_PATH already exists and is not a symlink. Refusing to touch it." >&2
    exit 1
else
    ln -s "$SUBMOD_DIR" "$SYMLINK_PATH"
    echo "OK    created symlink: $SYMLINK_PATH -> $SUBMOD_DIR"
fi

# --- launcher .mod pointer file -----------------------------------------------
cat > "$MOD_FILE_PATH" <<EOF
name="Two Romes - Porta Nigra 3D"
version="0.1.0"
tags={ "Graphics" }
supported_version="v1.37.*"
path="$SYMLINK_PATH"
dependencies={ "Two Romes (A Co-op Scenario)" }
EOF
echo "OK    wrote launcher file: $MOD_FILE_PATH"

# --- safety confirmation: base mod entries are untouched ----------------------
if [ -e "$BASE_SYMLINK" ] && [ -e "$BASE_MOD_FILE" ]; then
    echo "OK    base mod untouched: $BASE_SYMLINK, $BASE_MOD_FILE still present"
else
    echo "WARN  base mod symlink or .mod file not found at expected path -- this script did not remove them; check manually:" >&2
    echo "      $BASE_SYMLINK" >&2
    echo "      $BASE_MOD_FILE" >&2
fi

echo "==> Done. In the EU4 launcher, tick BOTH 'Two Romes (A Co-op Scenario)' and 'Two Romes - Porta Nigra 3D'."
