"""OQBOT-1 boshi, 2-versiya: silliq yuzali tashqi shakl (birlik: mm, old tomon -Y).
Ishga tushirish: python bosh_shakl.py  → bosh.npz; so'ng blender -b -P bosh_sahna.py
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, map_coordinates
from skimage.measure import marching_cubes

ASOS = os.path.dirname(os.path.abspath(__file__))
G = 0.6     # to'r qadami
x = np.arange(-112, 112.01, G, dtype=np.float32)
y = np.arange(-118, 112.01, G, dtype=np.float32)
z = np.arange(-48, 244.01, G, dtype=np.float32)
X, Y, Z = x[:, None, None], y[None, :, None], z[None, None, :]

OQ, KOK, TILLA, QORA, NUR, BOYIN = range(6)


def smin(a, b, k):
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


def qadam(a, b, t):
    k = np.clip((t - a) / (b - a), 0, 1)
    return k * k * (3 - 2 * k)


def ell(c, r, e=2.0):
    """Ellipsoid; e>2 bo'lsa gorizontal kesimi to'rtburchakka yaqinlashadi."""
    qxy = (np.abs((X - c[0]) / r[0]) ** e + np.abs((Y - c[1]) / r[1]) ** e) ** (1 / e)
    qz = (Z - c[2]) / r[2]
    return (np.sqrt(qxy * qxy + qz * qz) - 1) * min(r)


def sd2d(nuqtalar, u, v, qadam_=.2):
    """Ko'pburchakning 2D ishorali masofasi (u, v) to'rida."""
    un, ux, vn, vx = u[0] - 2, u[-1] + 2, v[0] - 2, v[-1] + 2
    w, h = int((ux - un) / qadam_), int((vx - vn) / qadam_)
    rasm = Image.new("1", (w, h))
    ImageDraw.Draw(rasm).polygon([((a - un) / qadam_, (b - vn) / qadam_) for a, b in nuqtalar], fill=1)
    m = np.array(rasm, bool)
    d = (distance_transform_edt(~m) - distance_transform_edt(m)) * qadam_
    uu, vv = np.meshgrid((u - un) / qadam_, (v - vn) / qadam_, indexing="ij")
    return map_coordinates(d, [vv, uu], order=1).astype(np.float32)


def ravoq(y0=72, past=98, yelka=146, uch=166):
    """Peshtoq ravog'i: pastki burchaklari yumaloq, tepasi yumshoq uchli."""
    r = 16
    n = [(y0 - r + r * math.cos(t), past + r + r * math.sin(t))
         for t in np.linspace(-math.pi / 2, 0, 9)]
    for k in np.linspace(0, 1, 18):
        n.append((y0 * (1 - k ** 2.1), yelka + (uch - yelka) * math.sin(k * math.pi / 2) ** 1.1))
    return n + [(-a, b) for a, b in reversed(n[:-1])]


def yulduz(cx, cz, R, t=.72):
    return [(cx + (R if i % 2 == 0 else R * t) * math.sin(i * math.pi / 8),
             cz + (R if i % 2 == 0 else R * t) * math.cos(i * math.pi / 8)) for i in range(16)]


def bodom(cx, cy, b, uz=28, en=13):
    n = []
    for t in np.linspace(0, 2 * math.pi, 40, endpoint=False):
        a = uz / 2 * math.cos(t)
        c = en / 2 * math.sin(t) * (1 - .45 * math.cos(t)) + .0075 * (a + uz / 2) ** 2 - 2.5
        n.append((cx + a * math.cos(b) - c * math.sin(b), cy + a * math.sin(b) + c * math.cos(b)))
    return n


def yoy(belgi):
    n = [(belgi * 31 + (k - .5) * 36, 118 + 12 * (1 - (2 * k - 1) ** 2)) for k in np.linspace(0, 1, 25)]
    return [(a, b + 2.6) for a, b in n] + [(a, b - 2.6) for a, b in reversed(n)]


# 2D maydonlar. XZ: oldidan qarash, YZ: yondan, XY: tepadan
VISOR = sd2d(ravoq(), x, z)
PESHONA = sd2d([(-70, 148), (-54, 178), (-20, 193), (20, 193), (54, 178), (70, 148), (84, 118), (-84, 118)], x, z)
YULDUZ = sd2d(yulduz(0, 181, 9.5), x, z)
NUTQ = sd2d([(-20, 66), (20, 66), (20, 70), (-20, 70)], x, z)
KOZ = np.minimum(sd2d(yoy(1), x, z), sd2d(yoy(-1), x, z))
JAG_CHIZIQ = sd2d([(-46, 96), (46, 96), (30, 18), (-30, 18)], x, z)
YON = sd2d([(-70, 92), (-22, 92), (30, 82), (26, 40), (-8, 12), (-54, 26)], y, z)
YON_KOK = sd2d([(-60, 86), (-14, 86), (-30, 48), (-52, 36)], y, z)
ORQA = sd2d([(-20, 182), (20, 182), (13, 60), (-13, 60)], x, z)
TEPA = np.minimum.reduce([sd2d(bodom(34 * math.cos(t), 40 * math.sin(t), t), x, y)
                          for t in (math.pi * (.25 + k / 2) for k in range(4))] + [sd2d(yulduz(0, 2, 14), x, y)])


def tirqish(sd, chuqur, en=1.2):
    return chuqur * qadam(en, en * .3, np.abs(sd))


def maydonlar():
    d = smin(ell((0, 6, 150), (81, 96, 80)), ell((0, -12, 76), (59, 76, 74), 3.2), 20)
    asos = d.copy()
    old = qadam(-8, -22, Y)
    orq = qadam(22, 34, Y)

    # Yuza plastinalari: bo'rtma va ajratuvchi chiziqlar
    yp = PESHONA[:, None, :]
    d -= 3.2 * qadam(.8, -.8, yp) * old * qadam(1.5, -.5, -VISOR[:, None, :] + 3.5)
    d += tirqish(yp, 1.1) * old
    vs = VISOR[:, None, :]
    d += 6.5 * qadam(1.5, -1.5, vs) * old       # ko'z oynasi chuqurchasi
    d -= 1.3 * qadam(1, -1, np.abs(vs - 3) - 1.8) * old     # hoshiya
    d -= 1.6 * qadam(.5, -.5, YULDUZ[:, None, :]) * old
    d += tirqish(JAG_CHIZIQ[:, None, :], 1.0) * old * qadam(95, 90, Z)
    d += 2.4 * qadam(.7, -.7, NUTQ[:, None, :]) * old

    yon = YON[None, :, :]
    d -= 2.6 * qadam(.8, -.8, yon)
    d += tirqish(yon, 1.0)
    yk = YON_KOK[None, :, :]
    d += 1.2 * qadam(.6, -.6, yk)
    for k in range(3):
        d += 1.6 * qadam(.5, -.5, np.abs(Y + 54 + k * 8) - 1.6) * qadam(.5, -.5, yk + 4)

    d -= 1.8 * qadam(.7, -.7, ORQA[:, None, :]) * orq
    d += tirqish(ORQA[:, None, :], 1.0) * orq

    # Do'ppi: to'rt burchakli, past, jiyakli
    c = ell((0, 5, 190), (69, 83, 40), 5)
    c = np.maximum(c, 190 - Z)
    tepa = TEPA[:, :, None]
    c -= 1.2 * qadam(.5, -.5, tepa) * qadam(218, 224, Z)
    jiyak = np.maximum(ell((0, 5, 190), (71.5, 85.5, 42), 5), np.maximum(189 - Z, Z - 198))
    burchak = np.arctan2(Y - 5, X)
    romb = np.abs((burchak * 64 / (2 * math.pi)) % 1 - .5) * 8.5 + np.abs(Z - 194) - 3.2
    jiyak += .8 * qadam(.4, -.4, romb)
    d = np.minimum(smin(d, c, 1.2), jiyak)

    # Ko'z oynasi: yuzdan 1 mm ichkarida turgan bo'rtiq qora shisha
    shisha = np.maximum(asos + 1.2, np.maximum(-Y - 200, np.maximum(90 - Z, Z - 176)))
    d = np.minimum(d, np.maximum(shisha, Y + 10))

    # Quloqlar: yumaloq, ichida LED halqa
    r = np.sqrt((Y - 0) ** 2 + (Z - 128) ** 2)
    for b in (1, -1):
        ox = b * X
        q = np.maximum(np.maximum(r - 34, 66 - ox), ox - 91)
        q = np.maximum(q, (r + ox - 91 - 31) / math.sqrt(2))     # faska
        q += 1.8 * qadam(.5, -.5, r - 25) * qadam(85, 88, ox)    # ichki disk chuqurchasi
        d = smin(d, q, 3)

    # Bo'yin
    rb = np.sqrt(X ** 2 + (Y - 10) ** 2)
    boyin = np.maximum(np.maximum(rb - (30 + 1.2 * np.cos(Z * .42)), -32 - Z), Z - 60)
    return np.minimum(d, boyin)


def ichida(maydon, a, b, oa, ob):
    return map_coordinates(maydon, [(a - oa[0]) / G, (b - ob[0]) / G], order=1, mode="nearest")


def main():
    d = maydonlar()
    v, f, n, _ = marching_cubes(d, 0, spacing=(G, G, G))
    del d
    v += (x[0], y[0], z[0])
    p = v[f].mean(axis=1)
    px, py, pz = p[:, 0], p[:, 1], p[:, 2]
    m = np.full(len(f), OQ, np.int32)
    m[ichida(ORQA, px, pz, x, z) < 0] = OQ
    r = np.hypot(py, pz - 128)
    old = py < -8
    m[(pz < 25) & (np.hypot(px, py - 10) < 36)] = BOYIN
    yk = ichida(YON_KOK, py, pz, y, z) < 0
    m[yk & (np.abs(px) > 40)] = KOK
    pesh = ichida(PESHONA, px, pz, x, z) < -.6
    m[pesh & old & (ichida(VISOR, px, pz, x, z) > 5)] = KOK
    m[(np.abs(px) > 66) & (r < 34.5)] = KOK
    m[(np.abs(px) > 84) & (r > 25.3) & (r < 30)] = NUR
    vs = ichida(VISOR, px, pz, x, z)
    m[(vs > 1.2) & (vs < 4.8) & old] = TILLA
    m[(vs <= 1.2) & old] = QORA
    m[(ichida(KOZ, px, pz, x, z) < 0) & old] = NUR
    m[(ichida(NUTQ, px, pz, x, z) < 0) & old] = NUR
    m[(ichida(YULDUZ, px, pz, x, z) < 0) & old] = TILLA
    m[pz > 190] = KOK
    m[(pz > 189) & (pz < 199.5) & (np.hypot(px / 72, (py - 5) / 86) > .6)] = TILLA
    m[(ichida(TEPA, px, py, x, y) < 0) & (pz > 222)] = TILLA
    np.savez(os.path.join(ASOS, "bosh.npz"), v=v.astype(np.float32), f=f.astype(np.int32), m=m)
    print("uchburchak", len(f), "olcham", np.round(v.max(0) - v.min(0), 1))


if __name__ == "__main__":
    main()
