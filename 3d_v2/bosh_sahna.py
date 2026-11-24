"""bosh.npz dan rangli Blender sahnasi: oqbot_bosh_v2.blend va render/*.png"""
import bpy, math, os
import numpy as np
from mathutils import Vector

ASOS = os.path.dirname(os.path.abspath(__file__))
RENDER = os.path.join(ASOS, "render")


def material(nom, rang, metall=0.0, sillq=.3, nur=None):
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rang, 1)
    b.inputs["Metallic"].default_value = metall
    b.inputs["Roughness"].default_value = sillq
    if nur:
        b.inputs["Emission Color"].default_value = (*nur[0], 1)
        b.inputs["Emission Strength"].default_value = nur[1]
    m.diffuse_color = (*(nur[0] if nur else rang), 1)
    return m


def kamera(joy, maqsad, fayl, lens=85):
    sc = bpy.context.scene
    cam = bpy.data.objects.get("kamera")
    if cam is None:
        cam = bpy.data.objects.new("kamera", bpy.data.cameras.new("kamera"))
        sc.collection.objects.link(cam)
    cam.data.lens, cam.data.clip_end = lens, 20000
    cam.location = joy
    cam.rotation_mode = 'QUATERNION'
    cam.rotation_quaternion = (Vector(maqsad) - Vector(joy)).to_track_quat('-Z', 'Y')
    sc.camera = cam
    sc.render.filepath = os.path.join(RENDER, fayl)
    bpy.ops.render.render(write_still=True)


def main():
    os.makedirs(RENDER, exist_ok=True)
    bpy.ops.wm.read_factory_settings()
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    sc = bpy.context.scene
    sc.unit_settings.scale_length = .001
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = 96
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = 1200, 1200

    d = np.load(os.path.join(ASOS, "bosh.npz"))
    v, f, m = d["v"], d["f"], d["m"]
    me = bpy.data.meshes.new("OQBOT_bosh")
    me.vertices.add(len(v))
    me.vertices.foreach_set("co", v.ravel())
    me.loops.add(f.size)
    me.loops.foreach_set("vertex_index", f[:, ::-1].ravel())
    me.polygons.add(len(f))
    me.polygons.foreach_set("loop_start", np.arange(0, f.size, 3))
    me.polygons.foreach_set("material_index", m)
    me.polygons.foreach_set("use_smooth", np.ones(len(f), bool))
    me.update()
    me.validate()
    for mat in (material("oq", (.88, .89, .91), sillq=.2), material("kok", (.006, .03, .19), sillq=.25),
                material("tilla", (.83, .58, .22), 1, .3), material("qora", (.002, .002, .003), sillq=.05),
                material("nur", (0, 0, 0), nur=((.06, .45, 1), 30)), material("boyin", (.01, .01, .012), sillq=.4)):
        me.materials.append(mat)
    o = bpy.data.objects.new("OQBOT_bosh", me)
    sc.collection.objects.link(o)

    w = bpy.data.worlds.new("olam")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.018, .022, .035, 1)
    sc.world = w
    for nom, joy, kuch, ol in (("asosiy", (-500, -800, 650), 8e6, 700), ("yon", (850, -350, 200), 2e6, 500),
                               ("orqa", (0, 800, 550), 4e6, 700), ("past", (0, -600, -250), 6e5, 500)):
        l = bpy.data.lights.new(nom, 'AREA')
        l.energy, l.size = kuch, ol
        q = bpy.data.objects.new(nom, l)
        sc.collection.objects.link(q)
        q.location = joy
        q.rotation_mode = 'QUATERNION'
        q.rotation_quaternion = (Vector((0, 0, 110)) - Vector(joy)).to_track_quat('-Z', 'Y')

    t = (0, 0, 98)
    kamera((-440, -860, 190), t, "1_oldi_yon.png")
    kamera((0, -980, 110), t, "2_old.png")
    kamera((980, 0, 110), t, "3_yon.png")
    kamera((420, 850, 240), t, "4_orqa.png")
    kamera((0, -420, 860), (0, 0, 150), "5_tepa.png")

    # Fayl ochilganda ranglar darrov ko'rinsin
    for s in bpy.data.screens:
        for a in s.areas:
            if a.type == 'VIEW_3D':
                a.spaces[0].shading.type = 'MATERIAL'
                a.spaces[0].clip_end = 20000
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ASOS, "oqbot_bosh_v2.blend"))


main()
