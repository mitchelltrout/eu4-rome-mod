#!/usr/bin/env bash
# Static validator for the "Two Romes - Porta Nigra 3D" submod.
#
# No game launch. Checks that the whole binding chain
#   great_project -> ambient_object.txt -> entity .asset -> pdxmesh .gfx -> .mesh + DDS
# uses the exact same names end to end, that the mesh/textures exist on disk with the
# right DDS compression, and that the base mod under mod/two_romes/ is untouched.
#
# Prints one PASS/FAIL line per check. Exits 0 only if every check passed.

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SUBMOD_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
REPO_ROOT="$(cd "$SUBMOD_DIR/../.." && pwd)"

GP_FILE="$SUBMOD_DIR/common/great_projects/two_romes_monuments.txt"
AMBIENT_FILE="$SUBMOD_DIR/map/ambient_object.txt"
ENTITY_ASSET="$SUBMOD_DIR/gfx/entities/two_romes_porta_nigra_entity.asset"
GFX_FILE="$SUBMOD_DIR/interface/assets/two_romes_porta_nigra_assets.gfx"
MESH_REL="gfx/models/Buildings/two_romes_porta_nigra.mesh"
MESH_FILE="$SUBMOD_DIR/$MESH_REL"
DDS_DIR="$SUBMOD_DIR/gfx/models/Buildings"

EXPECT_AMBIENT_NAME="roman_porta_nigra"
EXPECT_ENTITY_NAME="two_romes_porta_nigra_entity"
EXPECT_PDXMESH_NAME="two_romes_porta_nigra_mesh"
EXPECT_GP_KEY="roman_porta_nigra"   # great_project key whose block must show/hide this ambient object

FAIL=0

pass() { echo "PASS  $1"; }
fail() { echo "FAIL  $1"; FAIL=1; }
section() { echo; echo "-- $1 --"; }

# Extract a single top-level "<key> = { ... }" block from a Paradox-script
# file using brace-depth counting, so the block is delimited correctly even
# though the file contains many other blocks/braces before and after it and
# the block itself contains nested { }. Prints nothing if the key's opening
# line is never found or its braces never close.
extract_block_by_key() {
    local file="$1" key="$2"
    awk -v key="$key" '
        BEGIN { depth = 0; capture = 0 }
        {
            if (!capture) {
                if ($0 ~ "^" key "[ \t]*=[ \t]*\\{") {
                    capture = 1
                } else {
                    next
                }
            }
            print
            line = $0; opens  = gsub(/\{/, "{", line)
            line = $0; closes = gsub(/\}/, "}", line)
            depth += opens - closes
            if (depth <= 0) exit
        }
    ' "$file"
}

# Extract the first top-level "type={ ... }" block (brace-depth counted)
# whose contents contain the given literal marker string. Blocks in
# ambient_object.txt are anonymous (no unique key per block), so this scopes
# by content instead of by name. Prints nothing if no block containing the
# marker is found.
extract_block_by_marker() {
    local file="$1" marker="$2"
    awk -v marker="$marker" '
        BEGIN { depth = 0; buf = "" }
        {
            if (depth == 0) {
                if ($0 ~ /^type=\{/) { buf = $0 "\n"; depth = 1 }
                next
            }
            buf = buf $0 "\n"
            line = $0; opens  = gsub(/\{/, "{", line)
            line = $0; closes = gsub(/\}/, "}", line)
            depth += opens - closes
            if (depth <= 0) {
                if (index(buf, marker) > 0) { printf "%s", buf; exit }
                buf = ""
            }
        }
    ' "$file"
}

# ---------------------------------------------------------------------------
section "Binding chain: name consistency"

# Hop 1: great_project on_built -> show_ambient_object=roman_porta_nigra
# Scoped to the roman_porta_nigra = { ... } block specifically (brace-depth
# extracted first) so a correct show_ambient_object value sitting on a
# DIFFERENT great_project's block cannot false-pass this check.
if [ -f "$GP_FILE" ]; then
    GP_BLOCK="$(extract_block_by_key "$GP_FILE" "$EXPECT_GP_KEY")"
    if [ -z "$GP_BLOCK" ]; then
        fail "great_projects: block '$EXPECT_GP_KEY = { ... }' not found (or never closes) in $GP_FILE"
    else
        GP_NAME="$(printf '%s\n' "$GP_BLOCK" | grep -oP 'show_ambient_object\s*=\s*\K\S+' | head -1)"
        if [ "$GP_NAME" = "$EXPECT_AMBIENT_NAME" ]; then
            pass "great_project '$EXPECT_GP_KEY' block: show_ambient_object = $EXPECT_AMBIENT_NAME ($GP_FILE)"
        else
            fail "great_project '$EXPECT_GP_KEY' block: show_ambient_object mismatch/missing (got '${GP_NAME:-<none>}', want '$EXPECT_AMBIENT_NAME') in $GP_FILE"
        fi
    fi
else
    fail "great_projects override file not found: $GP_FILE"
fi

# Hop 2: map/ambient_object.txt -> object name + entity type, SAME block.
# Blocks here are anonymous ("type={ ... }" repeated many times), so first
# find the one top-level block whose contents contain
# type="two_romes_porta_nigra_entity", then assert name="roman_porta_nigra"
# is inside THAT SAME block -- not merely present somewhere else in the file.
if [ -f "$AMBIENT_FILE" ]; then
    AO_BLOCK="$(extract_block_by_marker "$AMBIENT_FILE" "type=\"$EXPECT_ENTITY_NAME\"")"
    if [ -z "$AO_BLOCK" ]; then
        fail "ambient_object.txt: no type={ ... } block containing type=\"$EXPECT_ENTITY_NAME\" found"
    else
        pass "ambient_object.txt has type=\"$EXPECT_ENTITY_NAME\" block"
        if printf '%s\n' "$AO_BLOCK" | grep -q "name=\"$EXPECT_AMBIENT_NAME\""; then
            pass "ambient_object.txt: object name=\"$EXPECT_AMBIENT_NAME\" is inside the type=\"$EXPECT_ENTITY_NAME\" block"
        else
            fail "ambient_object.txt: name=\"$EXPECT_AMBIENT_NAME\" not found inside the type=\"$EXPECT_ENTITY_NAME\" block (same-block check)"
        fi
    fi
else
    fail "ambient_object.txt not found: $AMBIENT_FILE"
fi

# Hop 3: gfx/entities/*.asset -> name + pdxmesh
ENTITY_NAME=""
ENTITY_PDXMESH=""
if [ -f "$ENTITY_ASSET" ]; then
    ENTITY_NAME="$(grep -oP 'name\s*=\s*"\K[^"]+' "$ENTITY_ASSET" | head -1)"
    ENTITY_PDXMESH="$(grep -oP 'pdxmesh\s*=\s*"\K[^"]+' "$ENTITY_ASSET" | head -1)"
    if [ "$ENTITY_NAME" = "$EXPECT_ENTITY_NAME" ]; then
        pass "entity .asset name = $EXPECT_ENTITY_NAME"
    else
        fail "entity .asset name mismatch (got '${ENTITY_NAME:-<none>}', want '$EXPECT_ENTITY_NAME')"
    fi
    if [ "$ENTITY_PDXMESH" = "$EXPECT_PDXMESH_NAME" ]; then
        pass "entity .asset pdxmesh = $EXPECT_PDXMESH_NAME"
    else
        fail "entity .asset pdxmesh mismatch (got '${ENTITY_PDXMESH:-<none>}', want '$EXPECT_PDXMESH_NAME')"
    fi
else
    fail "entity .asset not found: $ENTITY_ASSET"
fi

# Hop 4: interface/assets/*.gfx -> pdxmesh name + file
GFX_NAME=""
GFX_FILE_REF=""
if [ -f "$GFX_FILE" ]; then
    GFX_NAME="$(grep -oP 'name\s*=\s*"\K[^"]+' "$GFX_FILE" | head -1)"
    GFX_FILE_REF="$(grep -oP 'file\s*=\s*"\K[^"]+' "$GFX_FILE" | head -1)"
    if [ "$GFX_NAME" = "$EXPECT_PDXMESH_NAME" ]; then
        pass ".gfx pdxmesh name = $EXPECT_PDXMESH_NAME"
    else
        fail ".gfx pdxmesh name mismatch (got '${GFX_NAME:-<none>}', want '$EXPECT_PDXMESH_NAME')"
    fi
    if [ "$GFX_FILE_REF" = "$MESH_REL" ]; then
        pass ".gfx pdxmesh file = $MESH_REL"
    else
        fail ".gfx pdxmesh file mismatch (got '${GFX_FILE_REF:-<none>}', want '$MESH_REL')"
    fi
else
    fail ".gfx asset file not found: $GFX_FILE"
fi

# Hop 4b: .gfx pdxmesh must be nested inside an objectTypes = { ... } block, not
# bare at the file root. In Clausewitz .gfx files a pdxmesh definition is only
# registered by the engine when it lives inside objectTypes = { }; a bare pdxmesh
# at the file root is silently ignored (no error, the model just never renders).
# The two checks above only grep name=/file= anywhere in the whole file, so they
# still PASS on a bare pdxmesh -- reuse extract_block_by_key (the same brace-depth
# helper Hop 1 uses) to scope the same name/file assertions to strictly INSIDE the
# objectTypes block, closing that false-pass hole.
if [ -f "$GFX_FILE" ]; then
    GFX_OBJECTTYPES_BLOCK="$(extract_block_by_key "$GFX_FILE" "objectTypes")"
    if [ -z "$GFX_OBJECTTYPES_BLOCK" ]; then
        fail ".gfx: no objectTypes = { ... } block found -- pdxmesh must be nested inside objectTypes = { }; a bare pdxmesh at file root is silently ignored by the engine (no error, model never renders)"
    else
        pass ".gfx has an objectTypes = { ... } block"
        GFX_NAME_IN_OBJECTTYPES="$(printf '%s\n' "$GFX_OBJECTTYPES_BLOCK" | grep -oP 'name\s*=\s*"\K[^"]+' | head -1)"
        GFX_FILE_IN_OBJECTTYPES="$(printf '%s\n' "$GFX_OBJECTTYPES_BLOCK" | grep -oP 'file\s*=\s*"\K[^"]+' | head -1)"
        if [ "$GFX_NAME_IN_OBJECTTYPES" = "$EXPECT_PDXMESH_NAME" ]; then
            pass ".gfx pdxmesh name=\"$EXPECT_PDXMESH_NAME\" is inside the objectTypes block"
        else
            fail ".gfx pdxmesh name mismatch/missing INSIDE objectTypes block (got '${GFX_NAME_IN_OBJECTTYPES:-<none>}', want '$EXPECT_PDXMESH_NAME')"
        fi
        if [ "$GFX_FILE_IN_OBJECTTYPES" = "$MESH_REL" ]; then
            pass ".gfx pdxmesh file=\"$MESH_REL\" is inside the objectTypes block"
        else
            fail ".gfx pdxmesh file mismatch/missing INSIDE objectTypes block (got '${GFX_FILE_IN_OBJECTTYPES:-<none>}', want '$MESH_REL')"
        fi
    fi
fi

# Cross-check: entity .asset's pdxmesh name must equal the .gfx's pdxmesh name
if [ -n "$ENTITY_PDXMESH" ] && [ "$ENTITY_PDXMESH" = "$GFX_NAME" ]; then
    pass "entity .asset pdxmesh matches .gfx pdxmesh name ($ENTITY_PDXMESH)"
else
    fail "entity .asset pdxmesh ('${ENTITY_PDXMESH:-<none>}') != .gfx pdxmesh name ('${GFX_NAME:-<none>}')"
fi

# Hop 5: .mesh exists on disk
if [ -f "$MESH_FILE" ]; then
    pass ".mesh exists on disk: $MESH_REL"
else
    fail ".mesh missing on disk: $MESH_FILE"
fi

# ---------------------------------------------------------------------------
section "DDS textures: existence + fourCC (offset 0x54)"

check_dds() {
    local name="$1" expected_fourcc="$2"
    local path="$DDS_DIR/$name"
    if [ ! -f "$path" ]; then
        fail "$name missing at $path"
        return
    fi
    local fourcc
    fourcc="$(xxd -s 0x54 -l 4 -p "$path" 2>/dev/null | xxd -r -p)"
    if [ "$fourcc" = "$expected_fourcc" ]; then
        pass "$name fourCC = $expected_fourcc"
    else
        fail "$name fourCC mismatch (got '$fourcc', want '$expected_fourcc')"
    fi
}

check_dds "porta_nigra_diffuse.dds" "DXT1"
check_dds "porta_nigra_normal.dds" "DXT1"
check_dds "porta_nigra_specular.dds" "DXT5"

# ---------------------------------------------------------------------------
section "Base mod untouched"

# Uncommitted working-tree changes under the base mod.
BASE_STATUS="$(cd "$REPO_ROOT" && git status --porcelain mod/two_romes/ 2>&1)"
if [ -z "$BASE_STATUS" ]; then
    pass "git status --porcelain mod/two_romes/ is empty (base mod untouched)"
else
    fail "mod/two_romes/ has uncommitted changes:"
    echo "$BASE_STATUS" | sed 's/^/      /'
fi

# Committed drift: diff the base mod between this branch's merge-base with
# master and HEAD. git status alone only sees the working tree, so this
# catches changes to mod/two_romes/ that were committed on this branch.
BASE_MERGE_BASE="$(cd "$REPO_ROOT" && git merge-base master HEAD 2>&1)"
if [ -z "$BASE_MERGE_BASE" ] || ! (cd "$REPO_ROOT" && git rev-parse --quiet --verify "${BASE_MERGE_BASE}^{commit}" >/dev/null 2>&1); then
    fail "could not compute merge-base with master (git merge-base master HEAD failed): $BASE_MERGE_BASE"
elif (cd "$REPO_ROOT" && git diff --quiet "$BASE_MERGE_BASE"..HEAD -- mod/two_romes/); then
    pass "git diff $BASE_MERGE_BASE..HEAD -- mod/two_romes/ is empty (base mod untouched since merge-base with master)"
else
    fail "mod/two_romes/ has committed changes between merge-base $BASE_MERGE_BASE and HEAD:"
    (cd "$REPO_ROOT" && git diff --stat "$BASE_MERGE_BASE"..HEAD -- mod/two_romes/) | sed 's/^/      /'
fi

# ---------------------------------------------------------------------------
echo
if [ "$FAIL" -eq 0 ]; then
    echo "RESULT: ALL CHECKS PASSED"
    exit 0
else
    echo "RESULT: ONE OR MORE CHECKS FAILED"
    exit 1
fi
