#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["pyvista==0.46.3", "numpy<3", "pillow<13"]
# ///
"""Draws a picture of one or more .3mf files for a README. The picture holds no metadata.

    scripts/render.py OUT.png MODEL.3mf [MODEL.3mf ...] --spool "Jade White" [--from X,Y,Z]

Files stand side by side. Parts of one file keep their layout. --from is the direction that
the camera looks from. --spool is a name from the table in docs/printer.md, and it sets the color
and the shine. Give one for all the files, or one for each file.
"""
import argparse
import pathlib
import sys
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
import pyvista as pv
from PIL import Image, ImageChops, ImageDraw

NS = {"m": "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"}
SIZE = (1600, 720)
FILL = 0.86  # How much of the card the parts may cover.
DARK_CARD, LIGHT_CARD = ((43, 52, 66), (24, 30, 40)), ((236, 239, 243), (205, 211, 219))
PRINTER = pathlib.Path(__file__).resolve().parent.parent / "docs/printer.md"
SHINE = {"PLA Matte": 0.03, "PLA Basic": 0.16, "PETG Basic": 0.32, "PETG Translucent": 0.24}
# Clear PETG prints frosted: pale and soft, so an edge behind it shows only faintly.
FROSTED, FROSTED_ALPHA = (232, 240, 242), 0.62


def load_spools():
    """Returns {name: (rgb, shine, alpha)} from the table in the printer notes."""
    spools = {}
    for line in PRINTER.read_text().splitlines():
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) == 5 and cells[1] in SHINE:
            if cells[3] == "clear":
                rgb, alpha = FROSTED, FROSTED_ALPHA
            else:
                # Plastic reflects some light, so black is never fully black and white never glows.
                rgb = tuple(min(238, max(26, int(cells[3][i:i + 2], 16))) for i in (1, 3, 5))
                alpha = 1.0
            if cells[0] in spools:
                sys.exit(f"error: docs/printer.md has two spools named {cells[0]}")
            spools[cells[0]] = (rgb, SHINE[cells[1]], alpha)
    return spools


def matrix(text):
    full = np.eye(4)
    if text:
        full[:, :3] = np.array(text.split(), float).reshape(4, 3)
    return full.T


def load(path):
    """Returns the mesh of each part, in the place that the plate gives it."""
    with zipfile.ZipFile(path) as box:
        root = ET.fromstring(box.read("3D/3dmodel.model"))
    objects = {o.get("id"): o for o in root.iterfind(".//m:object", NS)}
    parts = []
    for item in root.iterfind("m:build/m:item", NS):
        thing = objects[item.get("objectid")]
        points = np.array([[float(v.get(a)) for a in "xyz"] for v in thing.iterfind(".//m:vertex", NS)])
        faces = np.array([[int(t.get(a)) for a in ("v1", "v2", "v3")] for t in thing.iterfind(".//m:triangle", NS)])
        mesh = pv.PolyData.from_regular_faces(points, faces).transform(matrix(item.get("transform")), inplace=False)
        parts.append(mesh)
    return parts


parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
parser.add_argument("out")
parser.add_argument("models", nargs="+")
parser.add_argument("--from", dest="eye", default="-0.6,-1.2,1.1")
parser.add_argument("--spool", action="append", required=True)
args = parser.parse_args()
spools = load_spools()
for name in args.spool:
    if name not in spools:
        sys.exit(f"error: no spool named {name}. docs/printer.md has: {', '.join(spools)}")
if len(args.spool) not in (1, len(args.models)):
    sys.exit("error: give one --spool for all the files, or one for each file")
chosen = [spools[args.spool[min(i, len(args.spool) - 1)]] for i in range(len(args.models))]
if len({alpha for _, _, alpha in chosen}) > 1:
    sys.exit("error: draw clear and solid spools in separate pictures")

view = pv.Plotter(off_screen=True, window_size=[4000, 3000], lighting="none")
offset = 0.0
for index, path in enumerate(args.models):
    parts = load(path)
    low = min(m.bounds[0] for m in parts)
    high = max(m.bounds[1] for m in parts)
    middle = (min(m.bounds[2] for m in parts) + max(m.bounds[3] for m in parts)) / 2
    color, shine, alpha = chosen[index]
    for mesh in parts:
        mesh = mesh.translate([offset - low, -middle, -mesh.bounds[4]], inplace=False)
        mesh = mesh.compute_normals(split_vertices=True, feature_angle=28)
        view.add_mesh(mesh, color=color, smooth_shading=True, opacity=alpha,
                      ambient=0.18 if alpha == 1 else 0.36, diffuse=0.85 if alpha == 1 else 0.7,
                      specular=shine, specular_power=18)
    offset += high - low + 14
for spot, power in (((-1, -1.2, 2.2), 0.75), ((2, -0.6, 0.9), 0.32), ((0.2, 2, 1), 0.28)):
    view.add_light(pv.Light(position=spot, focal_point=(0, 0, 0), light_type="scene light", intensity=power))
view.enable_parallel_projection()
view.view_vector([float(n) for n in args.eye.split(",")], viewup=(0, 0, 1))
view.reset_camera()
if alpha == 1:
    view.enable_ssao(radius=12, bias=0.4, kernel_size=128, blur=True)
else:
    view.enable_depth_peeling(8)
shot = Image.fromarray(view.screenshot(transparent_background=True, return_img=True)).convert("RGBA")
shot = shot.crop(shot.getchannel("A").getbbox())

# A dark part needs a light card.
top, bottom = LIGHT_CARD if max(0.3 * r + 0.6 * g + 0.1 * b for (r, g, b), _, _ in chosen) < 90 else DARK_CARD
wide, tall = SIZE
card = Image.new("RGBA", SIZE)
draw = ImageDraw.Draw(card)
for y in range(tall):
    draw.line([(0, y), (wide, y)], fill=tuple(round(a + (b - a) * y / tall) for a, b in zip(top, bottom)) + (255,))
scale = FILL * min(wide / shot.width, tall / shot.height)
shot = shot.resize((round(shot.width * scale), round(shot.height * scale)), Image.LANCZOS)
card.alpha_composite(shot, ((wide - shot.width) // 2, (tall - shot.height) // 2))
corners = Image.new("L", (2 * wide, 2 * tall))
ImageDraw.Draw(corners).rounded_rectangle([0, 0, 2 * wide - 1, 2 * tall - 1], 56, fill=255)
card.putalpha(ImageChops.multiply(card.getchannel("A"), corners.resize(SIZE, Image.LANCZOS)))
card.save(args.out, optimize=True)
