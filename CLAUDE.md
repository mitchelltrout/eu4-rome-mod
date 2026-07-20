
<!-- pdash:contract -->
@../.pdash/contract.md

## 3D Model Modding — Start Here

How to give an EU4 great project (monument) a custom on-map 3D model. Worked example:
`mod/two_romes_porta_nigra_submod/` (Porta Nigra, Steve's Germania capital, province 80).

### The 4-hop binding chain

A great project's on-map model is **not** a naming convention — it's an explicit chain
of four files, each hop keyed by an exact string match to the next. One typo anywhere
breaks the link silently (no model renders, no error).

1. **`common/great_projects/*.txt`** — the great_project's `on_built`/`on_destroyed`:
   ```
   on_built = { show_ambient_object = <ambient_key> }
   on_destroyed = { hide_ambient_object = <ambient_key> }
   ```
2. **`map/ambient_object.txt`** — placement registry. One `type={ }` block per model,
   containing an `object={ }` whose `name=` matches `<ambient_key>` above, plus the
   entity type name and the map position/rotation/scale:
   ```
   type={
       type="<entity_name>"
       scale=0.200000
       object={ name="<ambient_key>" position={ x y z } rotation={ x y z } }
   }
   ```
3. **`gfx/entities/*.asset`** — entity → pdxmesh:
   ```
   entity = { name = "<entity_name>" pdxmesh = "<pdxmesh_name>" }
   ```
4. **`interface/assets/*.gfx`** — pdxmesh → the actual mesh file. Unlike the `.asset`
   entity block and `ambient_object.txt`'s `type={ }` block above (both correctly
   bare — that's how vanilla ships them), `pdxmesh` is only valid when **nested
   inside an `objectTypes = { }` block**. A bare `pdxmesh` at the file root is
   silently ignored by the engine — no error, the model just never renders:
   ```
   objectTypes = {
       pdxmesh = {
           name = "<pdxmesh_name>"
           file = "gfx/models/Buildings/<file>.mesh"
           scale = 1.0
           cull_distance = 700.0f
       }
   }
   ```
   That `.mesh` file (PDX mesh format) sits beside its three DDS textures
   (`<name>_diffuse.dds`, `<name>_normal.dds`, `<name>_specular.dds`) — the mesh's
   material block is what actually references those DDS filenames, not the .gfx file.

`scripts/validate-submod.sh` in the Porta Nigra submod statically checks this whole
chain (name consistency at every hop + DDS existence/compression) without launching
the game — copy/adapt it for the next model.

### Toolchain

- **Blender 4.5**: `/media/mitchell/Data/tools/blender-4.5.11-linux-x64/blender`
  (headless: `--background --python <script>.py`).
- **io_pdx_mesh** addon is installed and patched for Blender 4.5 (the stock addon
  targets older Blender Python APIs). Import the exporter module in-script as
  `from bl_ext.user_default.io_pdx_mesh.pdx_blender import blender_import_export as bie`
  and call `bie.export_meshfile(path, exp_mesh=True, exp_skel=False, exp_locs=False)`.
- **DDS encoding** via ImageMagick, *not* Blender: `convert src.png -define dds:compression=dxt1 out.dds`
  (diffuse + normal → DXT1) and `-define dds:compression=dxt5` (specular → DXT5, alpha
  channel = shininess per PDX convention). Verify the encode with
  `xxd -s 0x54 -l 4 -p file.dds` — offset 0x54 is the DDS header's fourCC field.
- **Shader**: `PdxMeshStandard` (vanilla nammi2-era monuments use `PdxMeshSnow`
  instead — either works, `PdxMeshStandard` is simpler to wire from a Principled BSDF).

### Gotchas

- **Procedural texture floats are written as sRGB bytes, not linear.** When a numpy
  array is pushed through `image.pixels.foreach_set()` → `image.save()` to an 8-bit
  PNG, Blender does **not** apply a linear→sRGB encode — the float lands in the file
  verbatim (`0.323` → byte `82` → `#52`). So author diffuse constants directly in
  **sRGB display values**. Treating them as linear and "converting" darkens the
  result by roughly a gamma, which is what made the first Porta Nigra ship a
  near-black `#100F0E` texture from a base of `0.085`. Check with
  `convert tex.png -resize 1x1 txt:` before encoding the DDS — one number tells you
  whether the stone is the colour you think it is.
- **Preview renders need `view_transform = 'Standard'`.** Blender 4.x defaults to
  AgX, which darkens and desaturates hard enough that a self-inspection render can't
  be trusted to judge colour against reference art (it showed correct sandstone as
  chocolate brown). Set `scene.view_settings.view_transform = 'Standard'` and
  `look = 'None'` so previews show the texture as authored.
- **Material setup is exact or the exporter silently drops textures.** The Blender
  material needs a custom property `mat["shader"] = "PdxMeshStandard"`, `use_nodes =
  True`, and the material must be assigned to the mesh's face material slot (not just
  created and left unused) — the exporter walks the shader node graph from the slot
  that's actually on the faces.
- **`map/ambient_object.txt` is a full-replace file**, not a per-key merge — a submod
  that only appends a new `type={ }` block still needs the *entire* vanilla file
  copied into the mod, with the new block appended at the end. Same is true for
  `common/great_projects/*.txt`: EU4 overrides great-project databases at the file
  level (same relative path wins via mod load order), so a submod editing one
  project's `on_built` must ship a full copy of that file with only the one field
  changed.
- **Province position** comes from vanilla `map/positions.txt`: find the province ID's
  entry, take its first (city) coordinate pair as the model's X/Z — no axis flip
  needed (cross-checked against Stonehenge/province 234's known-good placement). The
  Y value in `ambient_object.txt`'s `position={ x y z }` is height above terrain, not
  the province's second map coordinate.
- **Scale and rotation are an in-game-only guess.** There's no way to statically
  verify a model reads at the right size/facing — author a placeholder (compare
  `scale=` against nearby vanilla monuments of similar real-world size) and expect to
  tune `position`/`scale`/`rotation` in `ambient_object.txt` after actually looking at
  it in EU4. This does not require a redeploy if the submod folder is symlinked in —
  just reload the save.

### Pointers

- Worked example: `mod/two_romes_porta_nigra_submod/` (deploy/validate scripts,
  INSTALL.md, and `scripts/gen_porta_nigra.py` — the procedural Blender build script).
- Plan: `docs/superpowers/plans/porta-nigra-3d-submod.md`
- Research (traced the chain from vanilla Stonehenge, DDS formats, submod mechanics):
  `docs/superpowers/plans/porta-nigra-research.md`
