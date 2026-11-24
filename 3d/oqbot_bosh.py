"""OQBOT-1 boshi, 170 sm bo'y uchun (birlik: mm). Old tomon: -Y, tepa: +Z.
Printerga boradigan geometriya: python oqbot_bosh.py  → stl/*.stl, rang/*.stl, tekshiruv.json
Blender sahnasi va rasmlar: blender -b -P oqbot_render.py
"""
import json
import math
import os

import numpy as np
from manifold3d import CrossSection, FillRule, Manifold, Mesh

ASOS = os.path.dirname(os.path.abspath(__file__))
STL = os.path.join(ASOS, "stl")
RANG = os.path.join(ASOS, "rang")

# Sotib olingan ekranga qarab o'zgartiring: eni, balandligi, qalinligi
EKRAN = (136.0, 76.0, 14.0)
EKRAN_Y = -45.0
DEVOR = 3.0
Z_MARKAZ = 128.0
Z_QOPQOQ = 205.0
Y_KESIM = 38.0
QULOQ_Y = -5.0

#          z   a(eni/2) old   orqa
PROFIL = [(0,    46,   52,   56),
          (20,   58,   72,   62),
          (55,   74,   92,   78),
          (85,   80,   98,   86),
          (110,  82,  100,   92),
          (165,  83,  101,   97),
          (205,  78,   94,   92),
          (222,  64,   78,   76),
          (232,  46,   56,   54)]
Z_MIN, Z_MAX = PROFIL[0][0], PROFIL[-1][0]


def profil(z):
    def chiziqli(t):
        t = min(max(t, Z_MIN), Z_MAX)
        for p, q in zip(PROFIL, PROFIL[1:]):
            if t <= q[0]:
                k = (t - p[0]) / (q[0] - p[0])
                return [p[i] + (q[i] - p[i]) * k for i in range(1, 4)]
        return list(PROFIL[-1][1:])
    nam = [chiziqli(z + d) for d in range(-8, 9, 2)]
    return [sum(s[i] for s in nam) / len(nam) for i in range(3)]


def chaikin(n, marta=3):
    p = np.array(n, float)
    for _ in range(marta):
        q = np.roll(p, -1, axis=0)
        p = np.stack([p * .75 + q * .25, p * .25 + q * .75], axis=1).reshape(-1, 2)
    return p


def kesim(z, ofset=0.0):
    """Sakkiz qirrali kesim: old tomonda qirra, tepada do'ppidek to'rtburchakka o'tadi."""
    a, f, b = profil(z)
    a, f, b = a + ofset, f + ofset, b + ofset
    s = min(max((z - Z_QOPQOQ) / 17, 0), 1)     # 0: sakkiz qirra, 1: do'ppi to'rtburchagi
    ong = [(a * (.55 + .2 * s), -f * (.90 + .1 * s)),
           (a * (.92 + .08 * s), -f * (.52 + .24 * s)),
           (a, -f * .08),
           (a * (.96 + .04 * s), b * (.45 + .3 * s)),
           (a * (.62 + .13 * s), b * (.92 + .08 * s))]
    n = [(0, -f)] + ong + [(0, b)] + [(-x, y) for x, y in reversed(ong)]
    return chaikin(n)


def qattiq(ofset=0.0, halqa=80):
    H = Z_MAX - Z_MIN
    qatorlar = []
    for i in range(halqa + 1):
        z = Z_MIN + H * i / halqa
        z2 = Z_MIN - ofset + (z - Z_MIN) * (H + 2 * ofset) / H
        k = kesim(z, ofset)
        qatorlar.append(np.column_stack([k, np.full(len(k), z2)]))
    n = len(qatorlar[0])
    v = np.vstack(qatorlar + [[[0, 0, qatorlar[0][0, 2]]], [[0, 0, qatorlar[-1][0, 2]]]])
    past, tepa = len(v) - 2, len(v) - 1
    t = []
    for i in range(halqa):
        for j in range(n):
            a, b = i * n + j, i * n + (j + 1) % n
            c, d = a + n, b + n
            t += [(a, b, d), (a, d, c)]
    for j in range(n):
        t.append((past, (j + 1) % n, j))
        t.append((tepa, halqa * n + j, halqa * n + (j + 1) % n))
    m = Manifold(Mesh(np.array(v, np.float32), np.array(t, np.uint32)))
    assert m.status().name == "NoError", m.status()
    return m


KESH = {}


def Q(ofset=0.0):
    if ofset not in KESH:
        KESH[ofset] = qattiq(ofset)
    return KESH[ofset]


def quti(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))


def prizma(nuqta, boshi, oxiri, oq):
    """oq='Y': nuqtalar (x,z); 'X': (y,z); 'Z': (x,y). Oraliq [boshi, oxiri] o'q bo'yicha."""
    p = CrossSection([[tuple(map(float, q)) for q in nuqta]], FillRule.EvenOdd).extrude(oxiri - boshi)
    if oq == 'Z':
        return p.translate((0, 0, boshi))
    if oq == 'X':       # (u,v,w) → (w,u,v)
        return p.transform([[0, 0, 1, boshi], [1, 0, 0, 0], [0, 1, 0, 0]])
    return p.transform([[1, 0, 0, 0], [0, 0, -1, oxiri], [0, 1, 0, 0]])     # (u,v,w) → (u,-w,v)


def silindr(r, p0, p1, tomon=64, burilish=0.0):
    """Faqat X, Y yoki Z o'qiga parallel."""
    p0, p1 = np.array(p0, float), np.array(p1, float)
    o = int(np.argmax(np.abs(p1 - p0)))
    asos = np.minimum(p0, p1)
    uz = abs(p1[o] - p0[o])
    m = Manifold.cylinder(uz, r, r, tomon)
    if burilish:
        m = m.rotate((0, 0, burilish))
    if o == 2:
        return m.translate(tuple(asos))
    if o == 0:
        return m.transform([[0, 0, 1, asos[0]], [1, 0, 0, asos[1]], [0, 1, 0, asos[2]]])
    return m.transform([[0, 1, 0, asos[0]], [0, 0, 1, asos[1]], [1, 0, 0, asos[2]]])


def ravoq(ofset=0.0):
    """Registon peshtoqidek uchli ravoq: ingichka, jiddiy ko'z tirqishi."""
    y, past, yelka, uch = 64 + ofset, 104 - ofset, 140, 156 + ofset * 1.4
    r = 10
    n = []
    for i in range(7):
        t = -math.pi / 2 + (math.pi / 2) * i / 6
        n.append((y - r + r * math.cos(t), past + r + r * math.sin(t)))
    for i in range(15):
        k = i / 14
        n.append((y * (1 - k ** 1.8), yelka + (uch - yelka) * math.sin(k * math.pi / 2) ** 1.25))
    return n + [(-x, z) for x, z in reversed(n[:-1])]


def yulduz(cx, cz, R):
    r = R * .72
    return [(cx + (R if i % 2 == 0 else r) * math.sin(i * math.pi / 8),
             cz + (R if i % 2 == 0 else r) * math.cos(i * math.pi / 8)) for i in range(16)]


def bodom(cx, cy, burchak, uzun=26, en=12):
    """Chust do'ppisidagi bodom (qalampir) naqshi, uchi bukilgan."""
    n = []
    for i in range(36):
        t = 2 * math.pi * i / 36
        x = uzun / 2 * math.cos(t)
        y = en / 2 * math.sin(t) * (1 - .45 * math.cos(t)) + .0075 * (x + uzun / 2) ** 2 - 2.5
        n.append((x, y))
    c, s = math.cos(burchak), math.sin(burchak)
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in n]


def kesim_x(z, y, ofset):
    """Kesim chizig'ining berilgan y dagi musbat x qiymati."""
    k = kesim(z, ofset)
    eng = 0.0
    for p, q in zip(k, np.roll(k, -1, axis=0)):
        if (p[1] - y) * (q[1] - y) <= 0 and p[1] != q[1]:
            eng = max(eng, p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1]))
    return eng


def kesim_nuqta(z, ofset, burchak):
    k = kesim(z, ofset)
    b = np.degrees(np.arctan2(k[:, 1], k[:, 0])) % 360
    return tuple(k[int(np.argmin(np.abs((b - burchak + 180) % 360 - 180)))])


# ------------------------------------------------------------ bo'rtma plastinalar

YON = [(-70, 100), (20, 96), (34, 50), (16, 8), (-40, 8), (-74, 44)]
JAG = [(-30, 100), (30, 100), (44, 62), (20, 2), (-20, 2), (-44, 62)]
PESHONA = [(-78, 126), (-62, 165), (-34, 200), (34, 200), (62, 165), (78, 126), (78, 112), (-78, 112)]
ORQA = [(-26, 198), (26, 198), (18, 30), (-18, 30)]
ORQA_TIRQISH = (160, 135, 110, 85)


def tirqishlar():
    t = quti(-24, 24, -130, -40, 54, 60)
    for belgi in (1, -1):
        for i in range(4):
            y = -56 + i * 14
            t += quti(min(belgi * 40, belgi * 120), max(belgi * 40, belgi * 120), y, y + 5, 30, 68)
    for z in ORQA_TIRQISH:
        t += quti(-12, 12, 60, 130, z, z + 5)
    return t


def qoplama(ustki, ostki):
    """Bo'rtma plastinalar, ustki/ostki ofset orasida."""
    q = Q(ustki) - Q(ostki)
    yon = prizma(YON, -130, 130, 'X') ^ q
    jag = prizma(JAG, -130, -30, 'Y') ^ q
    pesh = (prizma(PESHONA, -130, -20, 'Y') - prizma(ravoq(6), -131, 1, 'Y')) ^ q
    orq = prizma(ORQA, 20, 130, 'Y') ^ q
    return yon, jag, pesh, orq


def devor():
    s = Q(0) - Q(-DEVOR)
    yon, jag, pesh, orq = (b for b in qoplama(3.5, -1.2))
    jag2 = prizma(JAG, -130, -30, 'Y') ^ (Q(2.5) - Q(-1.2))
    orq2 = prizma(ORQA, 20, 130, 'Y') ^ (Q(2.5) - Q(-1.2))
    pesh2 = (prizma(PESHONA, -130, -20, 'Y') - prizma(ravoq(6), -131, 1, 'Y')) ^ (Q(4.5) - Q(-1.2))
    s = s + yon + jag2 + pesh2 + orq2
    s += prizma(ravoq(6.3), -130, 0, 'Y') ^ (Q(2) - Q(-1.2))
    s += prizma(yulduz(0, 176, 12), -130, 0, 'Y') ^ (Q(6) - Q(-1.2))

    # Bo'yin tagligi
    yc = 2.0
    s += quti(-80, 80, -80, 80, 0, 8) ^ Q(-1.5)
    s -= silindr(28, (0, yc, -5), (0, yc, 20))
    for k in range(4):
        t = math.radians(45 + 90 * k)
        s -= silindr(2.2, (36 * math.cos(t), yc + 36 * math.sin(t), -5), (36 * math.cos(t), yc + 36 * math.sin(t), 20), 24)

    s -= prizma(ravoq(0), -130, 0, 'Y')
    s -= tirqishlar()

    # Quloq teshiklari
    for belgi in (1, -1):
        x0, x1 = sorted((belgi * 60, belgi * 120))
        s -= silindr(30, (x0, QULOQ_Y, Z_MARKAZ), (x1, QULOQ_Y, Z_MARKAZ))
        for k in range(3):
            t = math.radians(90 + 120 * k)
            y, z = QULOQ_Y + 35 * math.cos(t), Z_MARKAZ + 35 * math.sin(t)
            s -= silindr(1.7, (x0, y, z), (x1, y, z), 24)
    return s


def flanes():
    return Q(-DEVOR + .5) - Q(-11)


def bosh_qismlari():
    s = devor()
    w, h, q = EKRAN

    # Ekran bloki: ko'z oynasi gardishiga joy qoldiriladi
    blok = quti(-110, 110, EKRAN_Y - 8, EKRAN_Y + q, Z_MARKAZ - h / 2 - 10, Z_MARKAZ + h / 2 + 10) ^ Q(-DEVOR + .5)
    blok -= prizma(ravoq(6.5), -130, 0, 'Y') ^ (Q(-2.8) - Q(-6.2))
    blok -= quti(-w / 2 - .3, w / 2 + .3, EKRAN_Y, EKRAN_Y + q + 5, Z_MARKAZ - h / 2 - .3, Z_MARKAZ + h / 2 + .3)
    blok -= quti(-w / 2 + 6, w / 2 - 6, EKRAN_Y - 30, EKRAN_Y + 1, Z_MARKAZ - h / 2 + 6, Z_MARKAZ + h / 2 - 6)
    for x in (-45, 45):
        for z in (Z_MARKAZ - h / 2 - 5, Z_MARKAZ + h / 2 + 5):
            blok -= silindr(1.3, (x, EKRAN_Y - 3, z), (x, EKRAN_Y + q + 1, z), 24)
    s += blok

    s += flanes() ^ quti(-130, 130, -130, 130, Z_QOPQOQ - 6, Z_QOPQOQ + 2)
    s += flanes() ^ quti(-130, 130, Y_KESIM - 6, Y_KESIM + 6, -10, Z_QOPQOQ + 2)
    s -= quti(-140, 140, -140, 140, Z_QOPQOQ, 260)
    s -= prizma(ravoq(0), -130, 0, 'Y')

    # Old/orqa vintlari: oldda 2.6 mm, orqada 3.4 mm
    teshik_old, teshik_orqa = [], []
    for z in (45, 90, 150, 190):
        x = kesim_x(z, Y_KESIM, -7)
        for b in (1, -1):
            teshik_old.append(silindr(1.3, (b * x, Y_KESIM - 7, z), (b * x, Y_KESIM + .1, z), 24))
            teshik_orqa.append(silindr(1.7, (b * x, Y_KESIM - .1, z), (b * x, Y_KESIM + 7, z), 24))
    s = sum(sorted(s.decompose(), key=lambda m: -m.volume())[1:], sorted(s.decompose(), key=lambda m: -m.volume())[0])
    old = s ^ quti(-130, 130, -160, Y_KESIM, -20, 260)
    orqa = s ^ quti(-130, 130, Y_KESIM, 160, -20, 260)
    for t in teshik_old:
        old -= t
    for t in teshik_orqa:
        orqa -= t

    # Tekislovchi shtiftlar
    for z in (65, 170):
        x = kesim_x(z, Y_KESIM, -7)
        for b in (1, -1):
            old += silindr(2, (b * x, Y_KESIM - .5, z), (b * x, Y_KESIM + 3.5, z), 24)
            orqa -= silindr(2.2, (b * x, Y_KESIM - 1, z), (b * x, Y_KESIM + 4, z), 24)

    # Do'ppi vintlari va shtiftlari
    vintlar = [kesim_nuqta(Z_QOPQOQ, -7, b) for b in (0, 180, 40, 140, 220, 320)]
    for x, y in vintlar:
        t = silindr(1.7, (x, y, Z_QOPQOQ - 7), (x, y, Z_QOPQOQ + 1), 24)
        old, orqa = old - t, orqa - t
    return old, orqa, vintlar


def bezaklar(ustki, ostki):
    q = Q(ustki) - Q(ostki)
    b = []
    for k in range(4):
        t = math.radians(45 + 90 * k)
        b.append(prizma(bodom(31 * math.cos(t), 36 * math.sin(t), t), Z_QOPQOQ + 14, 250, 'Z') ^ q)
    b.append(prizma(yulduz(0, 0, 13), Z_QOPQOQ + 14, 250, 'Z') ^ q)
    return b


def jiyak(ustki, ostki):
    """Do'ppi hoshiyasi."""
    return quti(-130, 130, -130, 130, Z_QOPQOQ - 2, Z_QOPQOQ + 9) ^ (Q(ustki) - Q(ostki))


def romblar():
    r = None
    n = 56
    for i in range(n):
        x, y = kesim_nuqta(Z_QOPQOQ + 3.5, 1.5, 360 * i / n)
        burchak = math.degrees(math.atan2(y, x))
        b = Manifold.cube((5, 5, 5), True).rotate((45, 0, 0)).rotate((0, 0, burchak)).translate((x, y, Z_QOPQOQ + 3.5))
        r = b if r is None else r + b
    return r


def doppi(vintlar):
    c = (Q(0) - Q(-DEVOR)) + jiyak(1.5, -1.3)
    for b in bezaklar(1.2, -1.3):
        c += b
    c -= romblar()
    c += flanes() ^ quti(-130, 130, -130, 130, Z_QOPQOQ - 2, Z_QOPQOQ + 6)
    c -= quti(-140, 140, -140, 140, -20, Z_QOPQOQ)
    for x, y in vintlar:
        c -= silindr(1.3, (x, y, Z_QOPQOQ - 1), (x, y, Z_QOPQOQ + 7), 24)
    return c


def koz_oynasi():
    v = prizma(ravoq(-.25), -130, 0, 'Y') ^ (Q(.6) - Q(-3.9))
    v += prizma(ravoq(5), -130, 0, 'Y') ^ (Q(-3.2) - Q(-5.8))
    return v


def quloq(b):
    M = (QULOQ_Y, Z_MARKAZ)
    x = lambda d: b * d

    def sil(r, d0, d1, tomon=64, burilish=0.0):
        return silindr(r, (x(d0), *M), (x(d1), *M), tomon, burilish)
    q = sil(40, 68, 101, 8, 22.5)           # sakkiz qirrali
    q -= Q(.1)
    q -= prizma(YON, -130, 130, 'X') ^ Q(3.6)
    q -= prizma(PESHONA, -130, -20, 'Y') ^ Q(4.6)
    q += sil(29.7, 78, 94)
    q -= sil(24, 60, 97)                    # 40 mm karnay joyi
    q -= sil(36, 98, 104) - sil(31, 97, 105)     # LED halqa ariqchasi
    for r, n in ((0, 1), (7, 8), (14, 8), (20, 16)):
        for k in range(n):
            t = 2 * math.pi * k / n
            y, z = QULOQ_Y + r * math.cos(t), Z_MARKAZ + r * math.sin(t)
            q -= silindr(1.5, (x(95), y, z), (x(104), y, z), 16)
    for k in range(3):
        t = math.radians(90 + 120 * k)
        y, z = QULOQ_Y + 35 * math.cos(t), Z_MARKAZ + 35 * math.sin(t)
        q -= silindr(1.3, (x(60), y, z), (x(92), y, z), 24)
    return q


def ekran_tutqich():
    q = quti(-55, 55, -8, 8, 0, 3)
    for x in (-45, 45):
        q -= silindr(1.7, (x, 0, -1), (x, 0, 4), 24)
    return q


# ------------------------------------------------------------ chiqish

def stl_yoz(m, yol):
    me = m.to_mesh()
    v, t = np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts)
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    n = np.cross(b - a, c - a)
    uz = np.linalg.norm(n, axis=1, keepdims=True)
    n = n / np.where(uz == 0, 1, uz)
    tur = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    y = np.zeros(len(t), tur)
    y["n"], y["v"] = n, np.stack([a, b, c], axis=1)
    with open(yol, "wb") as f:
        f.write(b"OQBOT-1".ljust(80, b"\0"))
        f.write(np.uint32(len(t)).tobytes())
        f.write(y.tobytes())


def malumot(m):
    a = m.bounding_box()
    return {"olcham_mm": [round(a[i + 3] - a[i], 1) for i in range(3)],
            "bolaklar_soni": len(m.decompose()),
            "hajm_sm3": round(m.volume() / 1000, 1),
            "manifold": m.status().name == "NoError"}


def eng_yupqa_devor():
    """Ichki jism 26 yo'nalishda d ga surilib tashqi jismdan chiqmasa, devor kamida d."""
    ichi, tashqi = Q(-DEVOR), Q(0)
    yonalish = [(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if (x, y, z) != (0, 0, 0)]
    for d in (3.0, 2.8, 2.6, 2.4, 2.2, 2.0, 1.6, 1.2):
        chiqdi = 0.0
        for v in yonalish:
            uz = math.sqrt(sum(c * c for c in v))
            chiqdi = max(chiqdi, (ichi.translate(tuple(c * d / uz for c in v)) - tashqi).volume())
        if chiqdi < 1:
            return d
    return None


def main():
    os.makedirs(STL, exist_ok=True)
    os.makedirs(RANG, exist_ok=True)
    old, orqa, vintlar = bosh_qismlari()
    c = doppi(vintlar)
    v = koz_oynasi()
    qo, qc = quloq(1), quloq(-1)
    qismlar = {"01_bosh_old": old, "02_bosh_orqa": orqa, "03_doppi_qopqoq": c, "04_koz_oynasi_andoza": v,
               "05_quloq_ong": qo, "06_quloq_chap": qc, "07_ekran_tutqich_2ta": ekran_tutqich()}
    w, h, q = EKRAN
    ekran = quti(-w / 2, w / 2, EKRAN_Y, EKRAN_Y + q, Z_MARKAZ - h / 2, Z_MARKAZ + h / 2)
    juftlar = {"visor_old": (v, old), "visor_ekran": (v, ekran), "ekran_old": (ekran, old), "ekran_quloq": (ekran, qo),
               "old_orqa": (old, orqa),
               "old_doppi": (old, c), "orqa_doppi": (orqa, c), "quloq_old": (qo, old), "quloq_doppi": (qo, c)}
    jami = old + orqa + c + qo + qc
    natija = {"qismlar": {k: malumot(m) for k, m in qismlar.items()},
              "tuqnashuv_mm3": {k: round((a ^ b).volume(), 1) for k, (a, b) in juftlar.items()},
              "yigilgan_bosh_mm": malumot(jami)["olcham_mm"],
              "eng_yupqa_devor_mm": eng_yupqa_devor()}
    for k, m in qismlar.items():
        stl_yoz(m, os.path.join(STL, k + ".stl"))

    # Faqat rasm uchun: rang qatlamlari va nurlar
    yon, _, _, _ = qoplama(3.56, 3.2)
    u = tirqishlar()
    rang = {"kok_yon": yon - u,
            "kok_jag": (prizma(JAG, -130, -30, 'Y') ^ (Q(2.56) - Q(2.2))) - u,
            "kok_peshona": (prizma(PESHONA, -130, -20, 'Y') - prizma(ravoq(6), -131, 1, 'Y')) ^ (Q(4.56) - Q(4.2)),
            "kok_orqa": (prizma(ORQA, 20, 130, 'Y') ^ (Q(2.56) - Q(2.2))) - u,
            "tilla_hoshiya": (prizma(ravoq(6.3), -130, 0, 'Y') - prizma(ravoq(.5), -131, 1, 'Y')) ^ (Q(2.06) - Q(1.5)),
            "tilla_yulduz": prizma(yulduz(0, 176, 12), -130, 0, 'Y') ^ (Q(6.06) - Q(5.5)),
            "tilla_jiyak": jiyak(1.56, 1.2) - romblar()}
    for i, b in enumerate(bezaklar(1.26, .9)):
        rang[f"tilla_bezak{i}"] = b
    for b in (1, -1):
        rang[f"nur_quloq{b}"] = silindr(35.7, (b * 98.3, QULOQ_Y, Z_MARKAZ), (b * 99.5, QULOQ_Y, Z_MARKAZ)) - \
            silindr(31.3, (b * 97, QULOQ_Y, Z_MARKAZ), (b * 101, QULOQ_Y, Z_MARKAZ))
    rang["nur_nutq"] = quti(-22, 22, -130, -80, 55, 59) ^ (Q(1.5) - Q(.5))
    for belgi in (1, -1):
        n = []
        for i in range(25):
            k = i / 24
            n.append((belgi * 31 + (k - .5) * 34, Z_MARKAZ - 4 + 9 * (1 - (2 * k - 1) ** 2)))
        yoy = [(x, z + 2.2) for x, z in n] + [(x, z - 2.2) for x, z in reversed(n)]
        rang[f"nur_koz{belgi}"] = prizma(yoy, -130, 0, 'Y') ^ (Q(.72) - Q(.5))
    for k, m in rang.items():
        stl_yoz(m, os.path.join(RANG, k + ".stl"))

    with open(os.path.join(ASOS, "tekshiruv.json"), "w", encoding="utf-8") as f:
        json.dump(natija, f, indent=1, ensure_ascii=False)
    print(json.dumps(natija, ensure_ascii=False))


if __name__ == "__main__":
    main()
