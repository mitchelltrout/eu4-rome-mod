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

FAIL=0

pass() { echo "PASS  $1"; }
fail() { echo "FAIL  $1"; FAIL=1; }
section() { echo; echo "-- $1 --"; }

# ---------------------------------------------------------------------------
section "Binding chain: name consistency"

# Hop 1: great_project on_built -> show_ambient_object=roman_porta_nigra
if [ -f "$GP_FILE" ]; then
    GP_NAME="$(grep -oP 'show_ambient_object\s*=\s*\K\S+' "$GP_FILE" | head -1)"
    if [ "$GP_NAME" = "$EXPECT_AMBIENT_NAME" ]; then
        pass "great_project show_ambient_object = $EXPECT_AMBIENT_NAME ($GP_FILE)"
    else
        fail "great_project show_ambient_object mismatch/missing (got '${GP_NAME:-<none>}', want '$EXPECT_AMBIENT_NAME') in $GP_FILE"
    fi
else
    fail "great_projects override file not found: $GP_FILE"
fi

# Hop 2: map/ambient_object.txt -> object name + entity type
if [ -f "$AMBIENT_FILE" ]; then
    if grep -q "type=\"$EXPECT_ENTITY_NAME\"" "$AMBIENT_FILE"; then
        pass "ambient_object.txt has type=\"$EXPECT_ENTITY_NAME\""
    else
        fail "ambient_object.txt missing type=\"$EXPECT_ENTITY_NAME\""
    fi
    if grep -q "name=\"$EXPECT_AMBIENT_NAME\"" "$AMBIENT_FILE"; then
        pass "ambient_object.txt has object name=\"$EXPECT_AMBIENT_NAME\""
    else
        fail "ambient_object.txt missing object name=\"$EXPECT_AMBIENT_NAME\""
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

BASE_STATUS="$(cd "$REPO_ROOT" && git status --porcelain mod/two_romes/ 2>&1)"
if [ -z "$BASE_STATUS" ]; then
    pass "git status --porcelain mod/two_romes/ is empty (base mod untouched)"
else
    fail "mod/two_romes/ has uncommitted changes:"
    echo "$BASE_STATUS" | sed 's/^/      /'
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
