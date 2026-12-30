"""Check meshes against Roblox's limits and export them as FBX. Runs inside Blender."""
import os

import bmesh
import bpy

MAX_TRIANGLES = 20_000  # Roblox limit per mesh


def check(obj, depsgraph):
    """Return (triangles, errors, warnings) for the mesh as it will be exported."""
    errors, warnings = [], []
    evaluated = obj.evaluated_get(depsgraph)
    mesh = evaluated.to_mesh()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    triangles = sum(len(f.verts) - 2 for f in bm.faces)
    open_edges = sum(1 for e in bm.edges if not e.is_manifold)
    ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
    bm.free()
    evaluated.to_mesh_clear()

    if triangles == 0:
        errors.append(f"{obj.name}: no faces")
    if triangles > MAX_TRIANGLES:
        errors.append(f"{obj.name}: {triangles} triangles, limit is {MAX_TRIANGLES}")
    if open_edges:
        warnings.append(f"{obj.name}: not watertight ({open_edges} open or non-manifold edges)")
    if ngons:
        warnings.append(f"{obj.name}: {ngons} faces with more than 4 sides")
    if any(abs(s - 1) > 1e-4 for s in obj.scale):
        warnings.append(f"{obj.name}: scale is not applied")
    return triangles, errors, warnings


def export_roblox(names, path, overwrite=False, animation=False):
    path = os.path.abspath(os.path.expanduser(path))
    report = {"path": path, "exported": False, "triangles": {}, "errors": [], "warnings": []}
    errors = report["errors"]

    if bpy.context.mode != "OBJECT":
        errors.append("switch to Object Mode first")
    if not os.path.isdir(os.path.dirname(path)):
        errors.append("destination folder does not exist")
    if os.path.exists(path) and not overwrite:
        errors.append("file already exists")

    objects = []
    depsgraph = bpy.context.evaluated_depsgraph_get()
    for name in names:
        obj = bpy.context.view_layer.objects.get(name)
        if obj is None:
            errors.append(f"{name}: not in the current view layer")
            continue
        if obj.type not in {"MESH", "ARMATURE"}:
            errors.append(f"{name}: is {obj.type}, only meshes and armatures are exported")
            continue
        if not obj.visible_get():
            errors.append(f"{name}: is hidden, so it would be skipped")
            continue
        if obj.type == "MESH":
            count, bad, warn = check(obj, depsgraph)
            report["triangles"][name] = count
            errors += bad
            report["warnings"] += warn
        objects.append(obj)
    if not objects:
        errors.append("nothing to export")
    if errors:
        return report

    view_layer = bpy.context.view_layer
    selected, active = list(bpy.context.selected_objects), view_layer.objects.active
    try:
        bpy.ops.object.select_all(action="DESELECT")
        for obj in objects:
            obj.select_set(True)
        view_layer.objects.active = objects[0]
        bpy.ops.export_scene.fbx(
            filepath=path,
            use_selection=True,
            object_types={"MESH", "ARMATURE"},
            apply_scale_options="FBX_SCALE_UNITS",
            path_mode="COPY",
            embed_textures=True,
            add_leaf_bones=False,
            bake_anim=animation,
        )
    finally:
        bpy.ops.object.select_all(action="DESELECT")
        for obj in selected:
            obj.select_set(True)
        view_layer.objects.active = active
    report["exported"] = os.path.isfile(path)
    report["bytes"] = os.path.getsize(path) if report["exported"] else 0
    return report
