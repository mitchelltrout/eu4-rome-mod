"""
Procedurally build the Porta Nigra submod monument model.

Run headless:
  /media/mitchell/Data/tools/blender-4.5.11-linux-x64/blender --background --python gen_porta_nigra.py

What this does, in order:
  1. Builds the gate as ONE joined mesh: a twin-arch gate storey, two arcaded
     galleries above it, two round towers rising through all three tiers with
     their own arched window arcades, engaged half-column pilasters between the
     arches, plain Roman cornices, and a raised central aedicula (statue niche +
     pediment). Arches are real cut geometry (boolean), not painted.
  2. UV-unwraps it (Smart UV Project) and flat-shades it (stylized/low-poly look).
  3. Procedurally generates diffuse/normal/specular pixel data with numpy (masonry
     block grid + per-block variation + fine grain noise -> height field -> normal
     map via Sobel gradient) and saves them as source PNGs to a scratch dir.
  4. Builds a PdxMeshStandard material wired: Base Color <- diffuse tex,
     Roughness <- specular tex, Normal <- Normal Map <- normal tex node. The image
     datablocks' filepath is then pointed (string only, no reload) at the FINAL
     gfx/models/Buildings/porta_nigra_{diffuse,normal,specular}.dds paths so the
     io_pdx_mesh exporter embeds exactly those basenames in the .mesh material block
     (see get_material_textures() / export_meshfile() in blender_import_export.py,
     which only ever writes os.path.split(image.filepath_from_user())[1]).
  5. Renders 4 preview PNGs (front / three-quarter / side / top) to dev_previews/.
  6. Exports the .mesh via io_pdx_mesh.

Design note -- this model is matched to the great-project UI art in
mod/two_romes/gfx/interface/great_projects/great_project_roman_porta_nigra.dds.
Two things that art gets right and an earlier pass of this script got wrong:
  * The Porta Nigra is an ARCADED Roman gatehouse. Its defining feature is the
    rows of round-arched openings divided by engaged columns. It has no
    crenellations -- merlons made the old model read as a generic medieval
    castle, so every parapet here is a plain stepped cornice instead.
  * The stone is grey-brown SANDSTONE, not black. "Nigra" describes the dark
    weathering patina the sandstone picked up over centuries, not the rock. The
    old diffuse averaged #100F0E (near-pure black); this one is calibrated to
    the UI art's own sampled midtone (see TARGET_MEAN_SRGB) with the darkening
    reintroduced as grime streaks and blotchy patina on top of sandstone.

Axis convention: origin at the base center, +Z up, GATE FACES +Y (the arch portals'
outward-facing normal points toward +Y -- a camera further out along +Y looking back
in -Y sees the front facade with both arches). Task 2 needs this for map rotation.

Overall height is held to ~25.4 units (the previous merlon build was ~24.8) so the
scale=0.200000 already tuned into map/ambient_object.txt stays valid.

Actual DDS encoding (DXT1/DXT1/DXT5) happens OUTSIDE this script via ImageMagick,
converting the scratch PNGs this script writes into the final .dds files at the
paths already burned into the material graph.
"""

import math
import os

import bpy
import numpy as np
import mathutils

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

SUBMOD_DIR = "~/Projects/eu4-rome-mod/mod/two_romes_porta_nigra_submod"
MESH_DIR = os.path.join(SUBMOD_DIR, "gfx/models/Buildings")
PREVIEW_DIR = os.path.join(SUBMOD_DIR, "dev_previews")
SCRATCH_DIR = "/tmp/porta_nigra_build"

MESH_OUT = os.path.join(MESH_DIR, "two_romes_porta_nigra.mesh")

DIFFUSE_DDS = os.path.join(MESH_DIR, "porta_nigra_diffuse.dds")
NORMAL_DDS = os.path.join(MESH_DIR, "porta_nigra_normal.dds")
SPECULAR_DDS = os.path.join(MESH_DIR, "porta_nigra_specular.dds")

DIFFUSE_SRC_PNG = os.path.join(SCRATCH_DIR, "porta_nigra_diffuse_src.png")
NORMAL_SRC_PNG = os.path.join(SCRATCH_DIR, "porta_nigra_normal_src.png")
SPECULAR_SRC_PNG = os.path.join(SCRATCH_DIR, "porta_nigra_specular_src.png")

os.makedirs(MESH_DIR, exist_ok=True)
os.makedirs(PREVIEW_DIR, exist_ok=True)
os.makedirs(SCRATCH_DIR, exist_ok=True)

TEX_SIZE = 1024

GATE_AXIS = "+Y"  # documented for Task 2

# ---------------------------------------------------------------------------
# Scene reset
# ---------------------------------------------------------------------------

bpy.ops.wm.read_homefile(use_empty=True)


# ---------------------------------------------------------------------------
# Geometry helpers
# ---------------------------------------------------------------------------

def add_box(name, cx, cy, cz, sx, sy, sz, rot_z=0.0):
    """Box centered at (cx,cy,cz) with full extents (sx,sy,sz), optional Z rotation."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, cy, cz))
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (sx, sy, sz)
    obj.rotation_euler[2] = rot_z
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    return obj


def add_cylinder(name, cx, cy, cz, radius, depth, rot_x=0.0, rot_z=0.0, vertices=20):
    """Cylinder centered at (cx,cy,cz); default axis +Z, rotate rot_x to lay it along Y."""
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=depth, vertices=vertices, location=(cx, cy, cz))
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = (rot_x, 0.0, rot_z)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    return obj


def add_pediment(name, cx, cy, cz, half_w, half_d, h):
    """Triangular prism (gable) spanning Y, apex on +Z, sitting with its base at cz."""
    mesh = bpy.data.meshes.new(name)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    verts = [
        (-half_w, -half_d, 0.0), (half_w, -half_d, 0.0), (0.0, -half_d, h),
        (-half_w, half_d, 0.0), (half_w, half_d, 0.0), (0.0, half_d, h),
    ]
    faces = [
        (0, 1, 2),      # front gable
        (5, 4, 3),      # back gable
        (0, 3, 4, 1),   # underside
        (1, 4, 5, 2),   # right slope
        (2, 5, 3, 0),   # left slope
    ]
    mesh.from_pydata([(x + cx, y + cy, z + cz) for (x, y, z) in verts], [], faces)
    mesh.update()
    return obj


def boolean_diff(target_obj, cutter_obj):
    mod = target_obj.modifiers.new(name="cut", type='BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.object = cutter_obj
    mod.solver = 'EXACT'
    bpy.context.view_layer.objects.active = target_obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter_obj, do_unlink=True)


def boolean_diff_multi(target_obj, cutters):
    """Difference a whole batch of cutters in ONE boolean op.

    Cutting ~40 arches one modifier at a time against a mesh that grows with every
    cut is slow and gets progressively flakier; joining a batch first is a single
    EXACT evaluation. Callers must only batch cutters that don't overlap EACH
    OTHER (self-intersecting cutter shells are what actually destabilises EXACT),
    which is why arch rows are cut in two passes -- all the rectangular jambs,
    then all the semicircular heads.
    """
    if not cutters:
        return
    if len(cutters) > 1:
        bpy.ops.object.select_all(action='DESELECT')
        for c in cutters:
            c.select_set(True)
        bpy.context.view_layer.objects.active = cutters[0]
        bpy.ops.object.join()
        cutter = bpy.context.active_object
    else:
        cutter = cutters[0]
    boolean_diff(target_obj, cutter)


def cut_flat_arch_row(target, tag, x_centers, arch_w, z_base, z_spring, y_center, y_depth):
    """Cut a row of round-arched openings into a wall whose faces point along Y.

    z_spring is where the semicircular head springs from; the head's radius is
    arch_w/2, so the apex lands at z_spring + arch_w/2.
    """
    r = arch_w / 2.0
    jambs, heads = [], []
    for i, cx in enumerate(x_centers):
        # Jamb box runs a hair PAST the springline so the head cut (second pass)
        # meets solid overlap rather than a coplanar face at exactly z_spring.
        top = z_spring + 0.06
        h = top - z_base
        jambs.append(add_box(f"{tag}_jamb{i}", cx, y_center, z_base + h / 2.0, arch_w, y_depth, h))
        heads.append(add_cylinder(f"{tag}_head{i}", cx, y_center, z_spring, r, y_depth,
                                  rot_x=math.radians(90), vertices=16))
    boolean_diff_multi(target, jambs)
    boolean_diff_multi(target, heads)


def cut_radial_arch_row(target, tag, cx, cy, radius, n, arch_w, z_base, z_spring, depth):
    """Cut n round-arched niches evenly around a cylindrical tower.

    Each niche is oriented radially: a cylinder's default +Z axis is swung to +Y
    by rot_x=-90, then rot_z=(theta-90) turns it to (cos t, sin t, 0) -- the
    outward radial at angle theta. The jamb box uses rot_z=theta+90 so its local
    X (the arch width) lands tangential and its local Y runs radially inward.
    """
    r = arch_w / 2.0
    jambs, heads = [], []
    # Niches are blind, not through-cuts: a see-through tower would expose an
    # undetailed interior back wall, and a solid silhouette reads better at map zoom.
    mid = radius - depth / 2.0 + 0.05
    for i in range(n):
        theta = 2.0 * math.pi * i / n
        px, py = cx + mid * math.cos(theta), cy + mid * math.sin(theta)
        top = z_spring + 0.06
        h = top - z_base
        jambs.append(add_box(f"{tag}_jamb{i}", px, py, z_base + h / 2.0,
                             arch_w, depth, h, rot_z=theta + math.pi / 2.0))
        heads.append(add_cylinder(f"{tag}_head{i}", px, py, z_spring, r, depth,
                                  rot_x=math.radians(-90), rot_z=theta - math.pi / 2.0,
                                  vertices=16))
    boolean_diff_multi(target, jambs)
    boolean_diff_multi(target, heads)


def add_dentil_row(tag, x0, x1, y_center, y_thick, z_bottom,
                   block_w=0.34, gap=0.34, h=0.32):
    """Fine dentil banding along a cornice.

    Kept deliberately small and tightly spaced -- this is classical dentil
    moulding, not battlements. Big widely-spaced blocks here are exactly what
    made an earlier pass read as a medieval castle.
    """
    objs = []
    step = block_w + gap
    n = max(1, int((x1 - x0) // step))
    span = n * block_w + (n - 1) * gap
    start = x0 + ((x1 - x0) - span) / 2.0 + block_w / 2.0
    for i in range(n):
        objs.append(add_box(f"{tag}_{i}", start + i * step, y_center,
                            z_bottom + h / 2.0, block_w, y_thick, h))
    return objs


def add_engaged_column(tag, cx, y_face, z0, z1, shaft_r=0.55):
    """Engaged column with a base and capital, standing proud of a facade."""
    return [
        add_cylinder(f"{tag}_base", cx, y_face, z0 + 0.2, shaft_r + 0.16, 0.4, vertices=12),
        add_cylinder(f"{tag}_shaft", cx, y_face, (z0 + z1) / 2.0, shaft_r, z1 - z0, vertices=12),
        add_cylinder(f"{tag}_cap", cx, y_face, z1 - 0.25, shaft_r + 0.20, 0.5, vertices=12),
    ]


def add_pilasters_flat(tag, x_positions, y_face, z0, z1, radius=0.34):
    """Engaged half-columns standing proud of a flat facade at y_face."""
    objs = []
    for i, px in enumerate(x_positions):
        objs.append(add_cylinder(f"{tag}_{i}", px, y_face, (z0 + z1) / 2.0,
                                 radius, z1 - z0, vertices=8))
    return objs


def add_pilasters_radial(tag, cx, cy, radius, n, z0, z1, offset=0.5, col_r=0.30):
    """Engaged half-columns around a tower, offset half a bay off the arch angles."""
    objs = []
    for i in range(n):
        theta = 2.0 * math.pi * (i + offset) / n
        px, py = cx + radius * math.cos(theta), cy + radius * math.sin(theta)
        objs.append(add_cylinder(f"{tag}_{i}", px, py, (z0 + z1) / 2.0,
                                 col_r, z1 - z0, vertices=8))
    return objs


# ---------------------------------------------------------------------------
# Build the gate
# ---------------------------------------------------------------------------

built_objects = []

# Storey bands (Z), matched against the great-project UI art:
#   * THREE arched passages cut clean through, not two.
#   * TWO storeys, not three. The arch storey is tall; the storey above it is
#     short and pierced only by SMALL windows. An earlier pass stacked two
#     full-height arcaded galleries -- one storey too many, with openings several
#     times too big, which is what stopped it reading as the same building.
Z_GATE_TOP = 11.0
Z_CORN1_TOP = 11.9
Z_UPPER_TOP = 16.6
Z_ROOF_TOP = 17.5

GH_HW = 10.0         # central block half-width (X)
GH_DH = 3.0          # central block half-depth (Y)

# --- gate storey: three through-cut passages, centre one widest and tallest ---
# (center_x, width, springline_z) -- apex = springline + width/2
GATE_ARCHES = [(-7.2, 4.2, 6.0), (0.0, 5.0, 6.5), (7.2, 4.2, 6.0)]
CUT_THROUGH = GH_DH * 2 + 6.0

gate_storey = add_box("gate_storey", 0, 0, Z_GATE_TOP / 2.0, GH_HW * 2, GH_DH * 2, Z_GATE_TOP)
for ai, (acx, aw, aspring) in enumerate(GATE_ARCHES):
    cut_flat_arch_row(gate_storey, f"portal{ai}", [acx], aw, 0.0, aspring, 0.0, CUT_THROUGH)
built_objects.append(gate_storey)

# Raised surrounds (archivolts): one plate per opening per face, with the SAME
# arch cut out of it so what remains is a moulded band framing the opening.
#
# These stay SEPARATE objects rather than being joined into the wall before the
# cut. Joining a plate flush to the facade puts two coplanar faces into the EXACT
# solver's input, and it answers by shredding the arch heads into fans of
# degenerate triangles. Each plate is also sunk 0.10 into the wall so no face of
# it is coplanar with the facade it sits on, which keeps the two from z-fighting.
for ai, (acx, aw, aspring) in enumerate(GATE_ARCHES):
    plate_h = aspring + aw / 2.0 + 0.6
    for face_sign in (1, -1):
        plate = add_box(f"surround{ai}_{face_sign}", acx,
                        face_sign * (GH_DH + 0.075), plate_h / 2.0,
                        aw + 0.9, 0.35, plate_h)
        cut_flat_arch_row(plate, f"sur{ai}_{face_sign}", [acx], aw,
                          0.0, aspring, 0.0, CUT_THROUGH)
        built_objects.append(plate)

# Engaged columns on the two main piers, front face only (never the hero angle from behind).
for ci, pier_x in enumerate((-3.8, 3.8)):
    built_objects += add_engaged_column(f"gate_col{ci}", pier_x, GH_DH, 0.5, 6.6)

# --- cornice over the arches, with dentil banding ---
built_objects.append(add_box("cornice_1", 0, 0, (Z_GATE_TOP + Z_CORN1_TOP) / 2.0,
                             GH_HW * 2 + 0.9, GH_DH * 2 + 0.9, Z_CORN1_TOP - Z_GATE_TOP))
for face_sign in (1, -1):
    built_objects += add_dentil_row(f"dentil1_{face_sign}", -GH_HW, GH_HW,
                                    face_sign * (GH_DH + 0.55), 0.30, Z_GATE_TOP - 0.34)

# --- upper storey: small windows only ---
# Centre is deliberately blank -- the aedicula lands on it.
UPPER_WIN_X = [-9.0, -6.5, -3.5, 3.5, 6.5, 9.0]
UPPER_WIN_W = 1.0
WIN_DEPTH = 0.6      # shallow blind recesses; they read as dark windows

upper = add_box("upper_storey", 0, 0, (Z_CORN1_TOP + Z_UPPER_TOP) / 2.0,
                GH_HW * 2, GH_DH * 2, Z_UPPER_TOP - Z_CORN1_TOP)
for face_sign in (1, -1):
    y_face = face_sign * (GH_DH - WIN_DEPTH / 2.0 + 0.05)
    cut_flat_arch_row(upper, f"upwin{face_sign}", UPPER_WIN_X, UPPER_WIN_W,
                      12.6, 14.0, y_face, WIN_DEPTH)
built_objects.append(upper)

# --- roof cornice with dentils ---
built_objects.append(add_box("cornice_roof", 0, 0, (Z_UPPER_TOP + Z_ROOF_TOP) / 2.0,
                             GH_HW * 2 + 0.9, GH_DH * 2 + 0.9, Z_ROOF_TOP - Z_UPPER_TOP))
for face_sign in (1, -1):
    built_objects += add_dentil_row(f"dentilR_{face_sign}", -GH_HW, GH_HW,
                                    face_sign * (GH_DH + 0.55), 0.30, Z_UPPER_TOP - 0.34)

# --- flanking towers: plain drums banded by mouldings, pierced by small windows ---
TOWER_X = 13.0
TOWER_TIERS = [
    # (z0,          z1,          radius, window_base or None)
    (0.0,          Z_GATE_TOP,   3.50, 8.3),
    (Z_CORN1_TOP,  Z_ROOF_TOP,   3.35, 13.2),
    (18.3,         20.5,         3.20, None),
]
TOWER_RINGS = [
    # (z0,         z1,          radius)
    (Z_GATE_TOP,   Z_CORN1_TOP, 3.72),
    (Z_ROOF_TOP,   18.3,        3.57),
    (20.5,         21.3,        3.42),
]
TOWER_WIN_N = 6

for sign in (-1, 1):
    tx = sign * TOWER_X
    for ti, (z0, z1, rad, win_base) in enumerate(TOWER_TIERS):
        tier = add_cylinder(f"tower{sign}_t{ti}", tx, 0, (z0 + z1) / 2.0, rad, z1 - z0, vertices=24)
        if win_base is not None:
            cut_radial_arch_row(tier, f"tw{sign}_w{ti}", tx, 0.0, rad, TOWER_WIN_N,
                                0.95, win_base, win_base + 1.15, 0.55)
        built_objects.append(tier)
    for ri, (z0, z1, rad) in enumerate(TOWER_RINGS):
        built_objects.append(add_cylinder(f"tower{sign}_ring{ri}", tx, 0, (z0 + z1) / 2.0,
                                          rad, z1 - z0, vertices=24))

# --- central aedicula: a framed RELIEF panel, not an opening ---
# The art's centrepiece is solid: a carved figure under a little gabled hood,
# framed by pilasters, under a dentil cornice, with statues on the corners.
AED_HW, AED_HD = 3.0, 2.4
AED_BOT, AED_TOP = 17.5, 22.6

built_objects.append(add_box("aed_plinth", 0, 0, AED_BOT + 0.3,
                             AED_HW * 2 + 0.7, AED_HD * 2 + 0.7, 0.6))

aed_body = add_box("aed_body", 0, 0, (AED_BOT + 0.6 + AED_TOP) / 2.0,
                   AED_HW * 2, AED_HD * 2, AED_TOP - AED_BOT - 0.6)
# Shallow recessed panel with a gabled head -- a frame for the carving, only
# 0.35 deep, so it never reads as a window you could see through.
panel_cut = add_box("aed_panel_cut", 0, AED_HD - 0.175, 20.1, 3.0, 0.36, 3.0)
boolean_diff(aed_body, panel_cut)
gable_cut = add_pediment("aed_gable_cut", 0, AED_HD - 0.175, 21.6, 1.5, 0.18, 0.8)
boolean_diff(aed_body, gable_cut)
built_objects.append(aed_body)

# The carved figure standing in the panel: a torso and head, blocked in simply.
built_objects.append(add_cylinder("aed_figure_body", 0, AED_HD - 0.30, 19.6, 0.42, 1.9, vertices=10))
built_objects.append(add_cylinder("aed_figure_head", 0, AED_HD - 0.30, 20.75, 0.24, 0.42, vertices=10))

built_objects += add_pilasters_flat("aed_pil", [-AED_HW + 0.35, AED_HW - 0.35],
                                    AED_HD, AED_BOT + 0.7, AED_TOP - 0.1, radius=0.30)

built_objects.append(add_box("aed_cornice", 0, 0, AED_TOP + 0.35,
                             AED_HW * 2 + 0.9, AED_HD * 2 + 0.9, 0.7))
for face_sign in (1, -1):
    built_objects += add_dentil_row(f"dentilA_{face_sign}", -AED_HW, AED_HW,
                                    face_sign * (AED_HD + 0.55), 0.30, AED_TOP - 0.32,
                                    block_w=0.28, gap=0.28, h=0.30)
built_objects.append(add_pediment("aed_pediment", 0, 0, AED_TOP + 0.7,
                                  AED_HW + 0.45, AED_HD + 0.45, 1.5))

# Small statues standing on the cornice corners, as in the art.
for si, sx in enumerate((-AED_HW - 0.25, AED_HW + 0.25)):
    built_objects.append(add_cylinder(f"aed_statue{si}", sx, AED_HD - 0.1, AED_TOP + 1.25,
                                      0.26, 1.1, vertices=8))

# --- join everything into one object ---
bpy.ops.object.select_all(action='DESELECT')
for obj in built_objects:
    obj.select_set(True)
bpy.context.view_layer.objects.active = built_objects[0]
bpy.ops.object.join()
fortress = bpy.context.active_object
fortress.name = "two_romes_porta_nigra"
fortress.data.name = "two_romes_porta_nigra"

# clean up geometry: merge doubles, recalc outward normals, flat shade (stylized look)
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.remove_doubles(threshold=0.001)
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode='OBJECT')

# io_pdx_mesh's tangent-space computation requires tris/quads only -- boolean
# cuts and cylinder end caps can leave n-gons, so triangulate just those.
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='DESELECT')
bpy.ops.mesh.select_face_by_sides(number=4, type='GREATER')
bpy.ops.mesh.quads_convert_to_tris(quad_method='BEAUTY', ngon_method='BEAUTY')
bpy.ops.object.mode_set(mode='OBJECT')

bpy.ops.object.shade_flat()

n_polys = len(fortress.data.polygons)
n_tris = sum(max(0, len(p.vertices) - 2) for p in fortress.data.polygons)
print(f"GEOMETRY-OK polys={n_polys} tris~={n_tris} verts={len(fortress.data.vertices)}")

bbox_corners = [fortress.matrix_world @ mathutils.Vector(c) for c in fortress.bound_box]
_xs = [c.x for c in bbox_corners]
_ys = [c.y for c in bbox_corners]
_zs = [c.z for c in bbox_corners]
print(f"BBOX x=({min(_xs):.2f},{max(_xs):.2f}) y=({min(_ys):.2f},{max(_ys):.2f}) z=({min(_zs):.2f},{max(_zs):.2f})")

# ---------------------------------------------------------------------------
# UV unwrap
# ---------------------------------------------------------------------------

bpy.ops.object.select_all(action='DESELECT')
fortress.select_set(True)
bpy.context.view_layer.objects.active = fortress
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.02)
bpy.ops.object.mode_set(mode='OBJECT')

# ---------------------------------------------------------------------------
# Procedural textures (numpy) -- masonry block grid -> diffuse / normal / spec
# ---------------------------------------------------------------------------

# Midtone sampled straight out of the great-project UI art (#9A8B7A). The diffuse
# is rescaled to hit exactly this mean below, so the on-map stone and the panel
# portrait agree on what colour the Porta Nigra is.
#
# These are sRGB DISPLAY values and every colour constant below is in the same
# space, because save_and_reload_image() writes the float array through to the
# 8-bit PNG verbatim -- Blender does NOT linear->sRGB encode on save here, so
# whatever we set is literally the byte that lands in the file (and then in the
# DDS). Treating these as linear and converting is what made an earlier pass ship
# a near-black texture: base 0.085 came out as #0F, not the intended stone.
TARGET_MEAN_SRGB = np.array([0.604, 0.545, 0.478])


def hash01(x):
    """Cheap deterministic pseudo-random in [0,1) from an integer/float array."""
    v = np.sin(x * 12.9898 + 78.233) * 43758.5453
    return v - np.floor(v)


def box_blur(a, radius=1, iterations=2):
    for _ in range(iterations):
        acc = np.zeros_like(a)
        cnt = 0
        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                acc = acc + np.roll(np.roll(a, dx, axis=1), dy, axis=0)
                cnt += 1
        a = acc / cnt
    return a


def norm01(a):
    return (a - a.min()) / (a.max() - a.min() + 1e-6)


def generate_textures(size=TEX_SIZE):
    W = H = size
    xs = np.arange(W)
    ys = np.arange(H)
    X, Y = np.meshgrid(xs, ys)
    rng = np.random.default_rng(1337)

    block_w, block_h = 96, 48
    row = (Y // block_h).astype(np.int64)
    offset = (row % 2) * (block_w // 2)
    xoff = (X + offset) % block_w
    yoff = Y % block_h

    edge_margin = 5
    dx_edge = np.minimum(xoff, block_w - 1 - xoff)
    dy_edge = np.minimum(yoff, block_h - 1 - yoff)
    edge_dist = np.minimum(dx_edge, dy_edge)
    groove = np.clip((edge_margin - edge_dist) / edge_margin, 0.0, 1.0)

    block_id = row.astype(np.float64) * 977.0 + ((X + offset) // block_w).astype(np.float64) * 131.0
    block_var = hash01(block_id)  # per-block pseudo-random 0..1

    fine_noise = box_blur(rng.random((H, W)), radius=1, iterations=2)

    # height field used for both diffuse shading cue and normal-map gradient
    height = 1.0 - groove * 0.65
    height = height + (block_var - 0.5) * 0.10
    height = box_blur(height, radius=1, iterations=1)

    # ---- weathering: blotchy patina + vertical grime streaks ----
    # Smart UV Project gives no coherent world-space layout, so "dark towards the
    # top of the building" isn't expressible here. Instead the darkening that
    # earns the name Nigra is baked as UV-space patina blotches and downward
    # streaks, which read as weathering under any unwrap.
    patina = norm01(box_blur(rng.random((H, W)), radius=3, iterations=4))
    streak = np.repeat(rng.random((1, W)), H, axis=0)
    streak = norm01(box_blur(streak, radius=2, iterations=2))
    # Weighted towards the blotches: an even patina/streak mix banded the towers
    # with obvious vertical stripes once it was on the model.
    grime = np.clip(0.65 * patina + 0.35 * streak, 0.0, 1.0) ** 1.6

    # ---- diffuse: warm sandstone, darkened by grime ----
    base_rgb = np.array([0.72, 0.645, 0.560])  # sRGB sandstone; exact mean set below
    lightness = 0.55 + 0.35 * norm01(height)
    lightness += 0.20 * (block_var - 0.5)
    lightness += 0.10 * (fine_noise - 0.5)
    lightness = np.clip(lightness, 0.12, 1.05)
    diffuse_rgb = base_rgb[None, None, :] * lightness[..., None]
    diffuse_rgb *= (1.0 - groove * 0.35)[..., None]  # darker mortar grooves

    soot = np.array([0.290, 0.267, 0.235])  # dark warm grey, ~#4A443C
    grime_amt = (0.45 * grime)[..., None]
    diffuse_rgb = diffuse_rgb * (1.0 - grime_amt) + soot[None, None, :] * grime_amt

    # Rescale so the mean lands exactly on the UI art's midtone. Doing this after
    # every darkening term means grime strength can be retuned without also having
    # to re-derive base_rgb to keep the overall colour on target.
    cur_mean = diffuse_rgb.reshape(-1, 3).mean(axis=0)
    diffuse_rgb *= (TARGET_MEAN_SRGB / np.maximum(cur_mean, 1e-6))[None, None, :]
    diffuse_rgb = np.clip(diffuse_rgb, 0.0, 1.0)
    print("DIFFUSE-MEAN srgb=", diffuse_rgb.reshape(-1, 3).mean(axis=0),
          " target=", TARGET_MEAN_SRGB)
    diffuse_rgba = np.dstack([diffuse_rgb, np.ones((H, W))])

    # ---- normal map: Sobel-style gradient of the height field ----
    strength = 2.2
    hx = (np.roll(height, -1, axis=1) - np.roll(height, 1, axis=1)) * strength
    hy = (np.roll(height, -1, axis=0) - np.roll(height, 1, axis=0)) * strength
    nz = np.ones_like(height)
    nlen = np.sqrt(hx * hx + hy * hy + nz * nz)
    nx, ny, nzc = -hx / nlen, -hy / nlen, nz / nlen
    normal_rgb = np.dstack([nx * 0.5 + 0.5, ny * 0.5 + 0.5, nzc * 0.5 + 0.5])
    normal_rgba = np.dstack([normal_rgb, np.ones((H, W))])

    # ---- specular: low gloss, alpha channel = shininess (PDX convention) ----
    spec_tint = 0.055 + 0.02 * (block_var - 0.5)[..., None]
    spec_rgb = np.repeat(np.clip(spec_tint, 0.02, 0.12), 3, axis=2)
    # Grimy stone is matte, so shininess drops wherever the patina is heaviest.
    shininess = 0.22 + 0.10 * (1.0 - groove) + 0.05 * (block_var - 0.5) - 0.12 * grime
    shininess = np.clip(shininess, 0.05, 0.45)
    spec_rgba = np.dstack([spec_rgb, shininess])

    return diffuse_rgba.astype(np.float32), normal_rgba.astype(np.float32), spec_rgba.astype(np.float32)


diffuse_arr, normal_arr, spec_arr = generate_textures(TEX_SIZE)


def save_and_reload_image(name, arr, filepath, alpha=True, colorspace='sRGB'):
    """Write the array to a PNG on disk, then re-load it as a fresh file-backed
    image datablock. A purely in-memory generated image (pixels.foreach_set with
    no backing file) fails to upload to the GPU in headless EEVEE Next (renders
    as flat magenta/"Texture Not Loaded") -- loading from the saved file avoids
    that entirely and is also just a more normal Blender texture workflow.
    """
    H, W = arr.shape[0], arr.shape[1]
    tmp_img = bpy.data.images.new(name + "_gen", width=W, height=H, alpha=alpha)
    flipped = np.flipud(arr)  # Blender pixel rows go bottom-to-top
    tmp_img.pixels.foreach_set(flipped.ravel().astype(np.float32))
    tmp_img.update()
    tmp_img.filepath_raw = filepath
    tmp_img.file_format = 'PNG'
    tmp_img.save()
    bpy.data.images.remove(tmp_img)

    img = bpy.data.images.load(filepath)
    img.name = name
    img.colorspace_settings.name = colorspace
    return img


diffuse_img = save_and_reload_image("porta_nigra_diffuse", diffuse_arr, DIFFUSE_SRC_PNG, alpha=False, colorspace='sRGB')
normal_img = save_and_reload_image("porta_nigra_normal", normal_arr, NORMAL_SRC_PNG, alpha=False, colorspace='Non-Color')
specular_img = save_and_reload_image("porta_nigra_specular", spec_arr, SPECULAR_SRC_PNG, alpha=True, colorspace='Non-Color')

print("TEXTURES-OK", DIFFUSE_SRC_PNG, NORMAL_SRC_PNG, SPECULAR_SRC_PNG)

# ---------------------------------------------------------------------------
# Material: PdxMeshStandard, wired diffuse/roughness/normal per exporter's
# get_material_textures() traversal (Base Color->diff, Roughness->spec, Normal->n)
# ---------------------------------------------------------------------------

mat = bpy.data.materials.new("porta_nigra_mat")
mat.use_nodes = True
mat["shader"] = "PdxMeshStandard"
nt = mat.node_tree
nodes = nt.nodes
links = nt.links
nodes.clear()

out_node = nodes.new("ShaderNodeOutputMaterial")
out_node.location = (400, 0)
bsdf = nodes.new("ShaderNodeBsdfPrincipled")
bsdf.location = (100, 0)
links.new(bsdf.outputs["BSDF"], out_node.inputs["Surface"])

diff_tex = nodes.new("ShaderNodeTexImage")
diff_tex.image = diffuse_img
diff_tex.location = (-500, 300)
links.new(diff_tex.outputs["Color"], bsdf.inputs["Base Color"])

spec_tex = nodes.new("ShaderNodeTexImage")
spec_tex.image = specular_img
spec_tex.location = (-500, 0)
links.new(spec_tex.outputs["Color"], bsdf.inputs["Roughness"])

norm_tex = nodes.new("ShaderNodeTexImage")
norm_tex.image = normal_img
norm_tex.location = (-500, -300)
norm_map = nodes.new("ShaderNodeNormalMap")
norm_map.location = (-200, -300)
links.new(norm_tex.outputs["Color"], norm_map.inputs["Color"])
links.new(norm_map.outputs["Normal"], bsdf.inputs["Normal"])

fortress.data.materials.clear()
fortress.data.materials.append(mat)

print("MATERIAL-OK", mat.name, mat.get("shader"))

# ---------------------------------------------------------------------------
# Preview renders
# ---------------------------------------------------------------------------

scene = bpy.context.scene
# EEVEE Next depends on real-time GPU shader compilation, which falls back to a
# flat magenta "shader failed to compile" color under headless software GL (no
# X display / llvmpipe) -- Cycles CPU rendering is reliable in that environment
# and is what we use for these self-inspection previews.
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = 64
scene.render.resolution_x = 960
scene.render.resolution_y = 720
scene.render.image_settings.file_format = 'PNG'
scene.render.film_transparent = False
# Blender 4.x defaults to the AgX view transform, which darkens and desaturates
# hard enough that these previews can't be trusted to judge stone colour against
# the UI art (it read the sandstone diffuse as chocolate brown). Standard shows
# the texture as authored, which is the point of a self-inspection render.
scene.view_settings.view_transform = 'Standard'
scene.view_settings.look = 'None'

world = bpy.data.worlds.new("preview_world")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.55, 0.62, 0.68, 1.0)
bg.inputs[1].default_value = 1.0
scene.world = world

sun = bpy.data.lights.new("sun", type='SUN')
sun.energy = 3.0
sun_obj = bpy.data.objects.new("sun", sun)
scene.collection.objects.link(sun_obj)
sun_obj.rotation_euler = (math.radians(55), 0, math.radians(35))

fill = bpy.data.lights.new("fill", type='SUN')
fill.energy = 0.8
fill_obj = bpy.data.objects.new("fill", fill)
scene.collection.objects.link(fill_obj)
fill_obj.rotation_euler = (math.radians(65), 0, math.radians(-140))

cam_data = bpy.data.cameras.new("preview_cam")
cam_obj = bpy.data.objects.new("preview_cam", cam_data)
scene.collection.objects.link(cam_obj)
scene.camera = cam_obj
# Orthographic, not perspective: the fortress is wide (X) and tall (Z) but very
# thin front-to-back (Y), so any perspective camera close enough to be a decent
# "hero shot" sees the near tower ~1.6x closer than the object center and it
# blows past the frame (this cropped both the side and three-quarter renders in
# an earlier pass). Ortho has no near/far magnification, so every view frames
# the true silhouette at true relative proportions -- also just the normal
# choice for a technical/asset-sheet style silhouette check like this one.
cam_data.type = 'ORTHO'
cam_data.clip_end = 2000.0


def point_camera(cam, location, target):
    cam.location = location
    direction = mathutils.Vector(target) - mathutils.Vector(location)
    cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()


bb_cx = (min(_xs) + max(_xs)) / 2.0
bb_cy = (min(_ys) + max(_ys)) / 2.0
bb_cz = (min(_zs) + max(_zs)) / 2.0
size_x = max(_xs) - min(_xs)
size_y = max(_ys) - min(_ys)
size_z = max(_zs) - min(_zs)

aspect = scene.render.resolution_x / scene.render.resolution_y  # >1 for our landscape 960x720


def fit_ortho_scale(half_w, half_h, margin=1.3):
    # Camera.ortho_scale == world-space width of the frame (sensor_fit='AUTO',
    # landscape resolution); frame height = ortho_scale / aspect.
    from_width = 2.0 * half_w * margin
    from_height = 2.0 * half_h * margin * aspect
    return max(from_width, from_height)


CENTER = (bb_cx, bb_cy, bb_cz)
DIST = 70.0  # ortho: magnitude only needs to clear the geometry, doesn't affect framing
diag_half = math.hypot(size_x, size_y) / 2.0

scale_front = fit_ortho_scale(size_x / 2.0, size_z / 2.0)
scale_side = fit_ortho_scale(size_y / 2.0, size_z / 2.0)
scale_tq = fit_ortho_scale(diag_half, size_z / 2.0)
scale_top = fit_ortho_scale(size_x / 2.0, size_y / 2.0)

tq_az = math.radians(40)
tq_loc = (DIST * math.sin(tq_az), DIST * math.cos(tq_az), bb_cz + size_z * 0.15)

VIEWS = {
    "porta_nigra_front": ((bb_cx, bb_cy + DIST, bb_cz), CENTER, scale_front),
    "porta_nigra_threequarter": (tq_loc, CENTER, scale_tq),
    "porta_nigra_side": ((bb_cx + DIST, bb_cy, bb_cz), CENTER, scale_side),
    "porta_nigra_top": ((bb_cx, bb_cy + 0.01, bb_cz + DIST), (bb_cx, bb_cy, min(_zs)), scale_top),
}

print(f"CAMDBG type={cam_data.type} clip_end={cam_data.clip_end}")
print(f"CAMDBG center={CENTER} size=({size_x:.2f},{size_y:.2f},{size_z:.2f}) "
      f"scale_front={scale_front:.2f} scale_side={scale_side:.2f} scale_tq={scale_tq:.2f} scale_top={scale_top:.2f}")
for view_name, (loc, target, ortho_scale) in VIEWS.items():
    cam_data.ortho_scale = ortho_scale
    point_camera(cam_obj, loc, target)
    print(f"CAMDBG {view_name} loc={tuple(cam_obj.location)} rot_euler={tuple(cam_obj.rotation_euler)}")
    out_path = os.path.join(PREVIEW_DIR, f"{view_name}.png")
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print("RENDER-OK", out_path)

# ---------------------------------------------------------------------------
# Export .mesh via io_pdx_mesh
# ---------------------------------------------------------------------------

# Point the image datablocks' filepath at the FINAL dds names (string only; this
# happens AFTER the preview renders above -- Cycles resolves "Non-Color" data
# images straight from image.filepath at render time, so retargeting this before
# rendering breaks the preview since the .dds files don't exist yet at this point
# in the pipeline). The PDX exporter only ever writes
# os.path.split(image.filepath_from_user())[1], so this is purely a label swap.
diffuse_img.filepath_raw = DIFFUSE_DDS
normal_img.filepath_raw = NORMAL_DDS
specular_img.filepath_raw = SPECULAR_DDS

from bl_ext.user_default.io_pdx_mesh.pdx_blender import blender_import_export as bie  # noqa: E402

bpy.ops.object.select_all(action='DESELECT')
fortress.select_set(True)
bpy.context.view_layer.objects.active = fortress

bie.export_meshfile(MESH_OUT, exp_mesh=True, exp_skel=False, exp_locs=False)
print("EXPORT-OK", MESH_OUT)
print(f"GATE_AXIS={GATE_AXIS}")
print(f"FINAL-STATS polys={n_polys} tris~={n_tris}")
