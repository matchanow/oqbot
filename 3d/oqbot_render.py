"""stl/ va rang/ dagi qismlardan Blender sahnasi: oqbot_bosh.blend va render/*.png
Ishga tushirish: blender -b -P oqbot_render.py   (Blender 4.2)
"""
import bpy, glob, math, os
from mathutils import Vector

ASOS = os.path.dirname(os.path.abspath(__file__))
RENDER = os.path.join(ASOS, "render")


def material(nom, rang, metall=0.0, sillq=0.3, nur=None):
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rang, 1)
    b.inputs["Metallic"].default_value = metall
    b.inputs["Roughness"].default_value = sillq
    if nur:
        b.inputs["Emission Color"].default_value = (*nur[0], 1)
        b.inputs["Emission Strength"].default_value = nur[1]
    return m


def yukla(yol, mat, burchak=32):
    bpy.ops.wm.stl_import(filepath=yol)
    o = bpy.context.selected_objects[0]
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.remove_doubles(threshold=0.001)
    bpy.ops.object.mode_set(mode='OBJECT')
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.shade_auto_smooth(angle=math.radians(burchak))
    o.data.materials.append(mat)
    return o


def kamera(joy, maqsad, fayl, lens=70):
    sc = bpy.context.scene
    cam = bpy.data.objects.get("kamera")
    if cam is None:
        cam = bpy.data.objects.new("kamera", bpy.data.cameras.new("kamera"))
        sc.collection.objects.link(cam)
    cam.data.lens = lens
    cam.data.clip_end = 20000
    cam.location = joy
    cam.rotation_mode = 'QUATERNION'
    cam.rotation_quaternion = (Vector(maqsad) - Vector(joy)).to_track_quat('-Z', 'Y')
    sc.camera = cam
    sc.render.filepath = os.path.join(RENDER, fayl)
    bpy.ops.render.render(write_still=True)


def main():
    os.makedirs(RENDER, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = 'METRIC'
    sc.unit_settings.scale_length = 0.001
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = 64
    sc.cycles.use_denoising = True
    sc.render.resolution_x = sc.render.resolution_y = 1300

    oq = material("oq", (.84, .85, .87), sillq=.25)
    kok = material("kok", (.008, .035, .2), sillq=.3)
    tilla = material("tilla", (.83, .58, .22), metall=1, sillq=.32)
    qora = material("qora", (.003, .003, .005), sillq=.06)
    nur = material("nur", (0, 0, 0), nur=((.05, .42, 1), 35))

    mat = {"01": oq, "02": oq, "03": kok, "04": qora, "05": kok, "06": kok}
    for yol in sorted(glob.glob(os.path.join(ASOS, "stl", "*.stl"))):
        k = os.path.basename(yol)[:2]
        if k in mat:
            yukla(yol, mat[k])
    for yol in sorted(glob.glob(os.path.join(ASOS, "rang", "*.stl"))):
        n = os.path.basename(yol)
        yukla(yol, kok if n.startswith("kok") else tilla if n.startswith("tilla") else nur)

    w = bpy.data.worlds.new("olam")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.03, .035, .05, 1)
    sc.world = w
    for nom, joy, kuch, ol in (("a", (-550, -750, 650), 7e6, 600), ("b", (800, -350, 250), 2.2e6, 500),
                               ("c", (0, 800, 500), 3.5e6, 600)):
        l = bpy.data.lights.new(nom, 'AREA')
        l.energy, l.size = kuch, ol
        o = bpy.data.objects.new(nom, l)
        sc.collection.objects.link(o)
        o.location = joy
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = (Vector((0, 0, 120)) - Vector(joy)).to_track_quat('-Z', 'Y')

    m = (0, 0, 115)
    kamera((-440, -780, 215), m, "1_oldi_yon.png")
    kamera((0, -920, 125), m, "2_old.png")
    kamera((920, 0, 125), m, "3_yon.png")
    kamera((380, 800, 260), m, "4_orqa.png")
    kamera((0, -380, 780), (0, 0, 165), "5_tepa_doppi.png")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ASOS, "oqbot_bosh.blend"))


main()
