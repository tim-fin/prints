#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["pyvista==0.46.3", "numpy<3", "pillow<13"]
# ///
"""Draws a picture of one or more .3mf files for a README. The picture holds no metadata.

    scripts/render.py OUT.png MODEL.3mf [MODEL.3mf ...] [--from X,Y,Z] [--color HEX ...]

Files stand side by side. Parts of one file keep their layout. --from is the direction that
the camera looks from. One --color applies to all, or give one for each file.
"""
import argparse
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
import pyvista as pv
from PIL import Image, ImageChops, ImageDraw

NS = {"m": "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"}
SIZE = (1600, 720)
FILL = 0.86  # How much of the card the parts may cover.
CARD_TOP, CARD_BOTTOM = (43, 52, 66), (24, 30, 40)


def matrix(text):
    full = np.eye(4)
    if text:
        full[:, :3] = np.array(text.split(), float).reshape(4, 3)
    return full.T


def load(path):
    """Returns (mesh, color) for each part, in the place that the plate gives it."""
    with zipfile.ZipFile(path) as box:
        root = ET.fromstring(box.read("3D/3dmodel.model"))
    colors = {g.get("id"): [b.get("displaycolor")[:7] for b in g]
              for g in root.iterfind(".//m:basematerials", NS)}
    objects = {o.get("id"): o for o in root.iterfind(".//m:object", NS)}
    parts = []
    for item in root.iterfind("m:build/m:item", NS):
        thing = objects[item.get("objectid")]
        points = np.array([[float(v.get(a)) for a in "xyz"] for v in thing.iterfind(".//m:vertex", NS)])
        faces = np.array([[int(t.get(a)) for a in ("v1", "v2", "v3")] for t in thing.iterfind(".//m:triangle", NS)])
        mesh = pv.PolyData.from_regular_faces(points, faces).transform(matrix(item.get("transform")), inplace=False)
        palette = colors.get(thing.get("pid"), ["#d9653b"])
        parts.append((mesh, palette[int(thing.get("pindex", 0))]))
    return parts


parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
parser.add_argument("out")
parser.add_argument("models", nargs="+")
parser.add_argument("--from", dest="eye", default="-0.6,-1.2,1.1")
parser.add_argument("--color", action="append", default=[])
args = parser.parse_args()

view = pv.Plotter(off_screen=True, window_size=[4000, 3000], lighting="none")
offset = 0.0
for index, path in enumerate(args.models):
    parts = load(path)
    low = min(m.bounds[0] for m, _ in parts)
    high = max(m.bounds[1] for m, _ in parts)
    middle = (min(m.bounds[2] for m, _ in parts) + max(m.bounds[3] for m, _ in parts)) / 2
    for mesh, color in parts:
        mesh = mesh.translate([offset - low, -middle, -mesh.bounds[4]], inplace=False)
        mesh = mesh.compute_normals(split_vertices=True, feature_angle=28)
        if args.color:
            color = args.color[min(index, len(args.color) - 1)]
        view.add_mesh(mesh, color=color, smooth_shading=True, ambient=0.18, diffuse=0.85,
                      specular=0.18, specular_power=18)
    offset += high - low + 14
for spot, power in (((-1, -1.2, 2.2), 0.75), ((2, -0.6, 0.9), 0.32), ((0.2, 2, 1), 0.28)):
    view.add_light(pv.Light(position=spot, focal_point=(0, 0, 0), light_type="scene light", intensity=power))
view.enable_parallel_projection()
view.view_vector([float(n) for n in args.eye.split(",")], viewup=(0, 0, 1))
view.reset_camera()
view.enable_ssao(radius=12, bias=0.4, kernel_size=128, blur=True)
shot = Image.fromarray(view.screenshot(transparent_background=True, return_img=True)).convert("RGBA")
shot = shot.crop(shot.getchannel("A").getbbox())

wide, tall = SIZE
card = Image.new("RGBA", SIZE)
draw = ImageDraw.Draw(card)
for y in range(tall):
    draw.line([(0, y), (wide, y)], fill=tuple(round(a + (b - a) * y / tall) for a, b in zip(CARD_TOP, CARD_BOTTOM)) + (255,))
scale = FILL * min(wide / shot.width, tall / shot.height)
shot = shot.resize((round(shot.width * scale), round(shot.height * scale)), Image.LANCZOS)
card.alpha_composite(shot, ((wide - shot.width) // 2, (tall - shot.height) // 2))
corners = Image.new("L", (2 * wide, 2 * tall))
ImageDraw.Draw(corners).rounded_rectangle([0, 0, 2 * wide - 1, 2 * tall - 1], 56, fill=255)
card.putalpha(ImageChops.multiply(card.getchannel("A"), corners.resize(SIZE, Image.LANCZOS)))
card.save(args.out, optimize=True)
