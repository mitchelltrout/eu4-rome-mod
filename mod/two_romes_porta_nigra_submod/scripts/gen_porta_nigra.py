"""
Procedurally build the Porta Nigra submod monument model.

Run headless:
  /media/mitchell/Data/tools/blender-4.5.11-linux-x64/blender --background --python gen_porta_nigra.py

What this does, in order:
  1. Builds a stylized black-gated Roman fortress mesh (central twin-arch gatehouse,
     two flanking multi-tier round towers, crenellated parapets, short wing walls)
     out of bmesh/bpy primitives + boolean arch cuts, joined into ONE mesh object.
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

Axis convention: origin at the base center, +Z up, GATE FACES +Y (the arch portals'
outward-facing normal points toward +Y -- a camera further out along +Y looking back
in -Y sees the front facade with both arches). Task 2 needs this for map rotation.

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


def boolean_diff(target_obj, cutter_obj):
    mod = target_obj.modifiers.new(name="cut", type='BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.object = cutter_obj
    mod.solver = 'EXACT'
    bpy.context.view_layer.objects.active = target_obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter_obj, do_unlink=True)


def add_crenellation_row(name_prefix, x0, x1, y_center, y_thick, z_top, merlon_h,
                          merlon_w=1.0, gap_w=0.8):
    """Row of merlons (with gaps) along X, centered within [x0,x1], sitting on top at z_top."""
    length = x1 - x0
    step = merlon_w + gap_w
    n = max(1, int(length // step))
    total_span = n * merlon_w + (n - 1) * gap_w
    start_x = x0 + (length - total_span) / 2.0 + merlon_w / 2.0
    objs = []
    for i in range(n):
        cx = start_x + i * step
        obj = add_box(f"{name_prefix}_{i}", cx, y_center, z_top + merlon_h / 2.0, merlon_w, y_thick, merlon_h)
        objs.append(obj)
    return objs


def add_ring_crenellation(name_prefix, cx, cy, radius, z_top, merlon_h,
                           n=16, keep_every=2, merlon_w=None, thick=0.9):
    """Ring of merlons around a circular tower top."""
    objs = []
    if merlon_w is None:
        merlon_w = (2 * math.pi * radius / n) * 0.62
    for i in range(n):
        if i % keep_every != 0:
            continue
        ang = 2 * math.pi * i / n
        px = cx + radius * math.cos(ang)
        py = cy + radius * math.sin(ang)
        # local X = radial thickness, local Y = tangential width, then rotate by ang
        obj = add_box(f"{name_prefix}_{i}", px, py, z_top + merlon_h / 2.0, thick, merlon_w, merlon_h, rot_z=ang)
        objs.append(obj)
    return objs


# ---------------------------------------------------------------------------
# Build the fortress
# ---------------------------------------------------------------------------

built_objects = []

# --- central gatehouse: lower block with twin round-arched portals ---
GH_HW = 6.0          # gatehouse half-width (X)
GH_DEPTH_HALF = 3.0  # gatehouse half-depth (Y)
PORTAL_W = 3.0
PORTAL_CX = 2.4      # portal centers at +-PORTAL_CX
PORTAL_WALL_TOP = 8.5
PORTAL_R = PORTAL_W / 2.0
GH_LOWER_TOP = 12.0

gatehouse_lower = add_box("gatehouse_lower", 0, 0, GH_LOWER_TOP / 2.0, GH_HW * 2, GH_DEPTH_HALF * 2, GH_LOWER_TOP)

cutter_len = GH_DEPTH_HALF * 2 + 6.0
for sign in (-1, 1):
    px = sign * PORTAL_CX
    box_cutter = add_box(f"portal_box_cut_{sign}", px, 0, PORTAL_WALL_TOP / 2.0, PORTAL_W, cutter_len, PORTAL_WALL_TOP)
    boolean_diff(gatehouse_lower, box_cutter)
    arch_cutter = add_cylinder(f"portal_arch_cut_{sign}", px, 0, PORTAL_WALL_TOP, PORTAL_R, cutter_len,
                                rot_x=math.radians(90), vertices=20)
    boolean_diff(gatehouse_lower, arch_cutter)

built_objects.append(gatehouse_lower)

# --- cornice ledge between lower block and upper attic ---
GH_UPPER_HW = 5.0
cornice = add_box("gatehouse_cornice", 0, 0, GH_LOWER_TOP + 0.2, GH_UPPER_HW * 2 + 0.6, GH_DEPTH_HALF * 2 + 0.4, 0.4)
built_objects.append(cornice)

# --- gatehouse upper attic block ---
GH_UPPER_TOP = 17.0
gatehouse_upper = add_box("gatehouse_upper", 0, 0, (GH_LOWER_TOP + 0.4 + GH_UPPER_TOP) / 2.0,
                           GH_UPPER_HW * 2, GH_DEPTH_HALF * 2 - 0.6, GH_UPPER_TOP - GH_LOWER_TOP - 0.4)
built_objects.append(gatehouse_upper)

# --- gatehouse parapet crenellation ---
built_objects += add_crenellation_row("gh_cren", -GH_UPPER_HW, GH_UPPER_HW, 0.0, GH_DEPTH_HALF * 2 - 0.6,
                                       GH_UPPER_TOP, 1.6, merlon_w=1.1, gap_w=0.8)

# --- flanking towers ---
TOWER_X = 13.0
TOWER_R1 = 3.2
TOWER_TIER1_TOP = 15.0
TOWER_R2 = 2.6
TOWER_TIER2_TOP = 23.0

for sign in (-1, 1):
    tx = sign * TOWER_X
    t1 = add_cylinder(f"tower_tier1_{sign}", tx, 0, TOWER_TIER1_TOP / 2.0, TOWER_R1, TOWER_TIER1_TOP, vertices=20)
    built_objects.append(t1)
    t2 = add_cylinder(f"tower_tier2_{sign}", tx, 0, (TOWER_TIER1_TOP + TOWER_TIER2_TOP) / 2.0, TOWER_R2,
                       TOWER_TIER2_TOP - TOWER_TIER1_TOP, vertices=20)
    built_objects.append(t2)
    built_objects += add_ring_crenellation(f"tower_cren_{sign}", tx, 0, TOWER_R2, TOWER_TIER2_TOP, 1.8,
                                            n=16, keep_every=2, thick=0.9)

# --- short wing walls connecting gatehouse to towers ---
WW_TOP = 8.0
WW_Y_HALF = 0.8
for sign in (-1, 1):
    x0 = sign * GH_HW
    x1 = sign * (TOWER_X - TOWER_R1)
    lo, hi = (x0, x1) if x0 < x1 else (x1, x0)
    cx = (lo + hi) / 2.0
    width = hi - lo
    wall = add_box(f"wing_wall_{sign}", cx, 0, WW_TOP / 2.0, width, WW_Y_HALF * 2, WW_TOP)
    built_objects.append(wall)
    built_objects += add_crenellation_row(f"ww_cren_{sign}", lo, hi, 0.0, WW_Y_HALF * 2, WW_TOP, 1.4,
                                           merlon_w=0.9, gap_w=0.7)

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


def generate_textures(size=TEX_SIZE):
    W = H = size
    xs = np.arange(W)
    ys = np.arange(H)
    X, Y = np.meshgrid(xs, ys)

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

    fine_noise = np.random.default_rng(1337).random((H, W))
    fine_noise = box_blur(fine_noise, radius=1, iterations=2)

    # height field used for both diffuse shading cue and normal-map gradient
    height = 1.0 - groove * 0.65
    height = height + (block_var - 0.5) * 0.10
    height = box_blur(height, radius=1, iterations=1)

    # ---- diffuse: dark weathered/blackened stone ----
    base_rgb = np.array([0.085, 0.078, 0.072])  # blackened charcoal-brown baseline
    lightness = 0.55 + 0.35 * (height - height.min()) / (height.max() - height.min() + 1e-6)
    lightness += 0.20 * (block_var - 0.5)
    lightness += 0.10 * (fine_noise - 0.5)
    lightness = np.clip(lightness, 0.12, 1.05)
    diffuse_rgb = base_rgb[None, None, :] * lightness[..., None]
    diffuse_rgb *= (1.0 - groove * 0.35)[..., None]  # darker mortar grooves
    diffuse_rgb = np.clip(diffuse_rgb, 0.0, 1.0)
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
    shininess = 0.22 + 0.10 * (1.0 - groove) + 0.05 * (block_var - 0.5)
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
