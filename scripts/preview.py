"""Run python scripts/preview.py with NumPy and Matplotlib."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import to_rgb
from matplotlib.tri import Triangulation
import numpy as np

root = Path(__file__).resolve().parents[1]
with (root / "metadata.csv").open(encoding="utf-8-sig") as f:
    rows = {r["sample_id"]: r for r in csv.DictReader(f)}

fig = plt.figure(figsize=(12, 6), facecolor="#090f1b", dpi=200)
canvas = fig.add_axes([0, 0, 1, 1])
canvas.set(xlim=(0, 1200), ylim=(0, 600))
canvas.axis("off")
white, muted, rule = "#edf4ff", "#9eafc6", "#2b384b"

def label(x, y, s, size=11, color=muted, align="left", mono=True):
    canvas.text(x, y, s, fontsize=size, color=color, ha=align, va="center",
                family="DejaVu Sans Mono" if mono else "DejaVu Sans")

def line(x, y, end, top, color=rule, width=.65):
    canvas.plot([x, end], [y, top], color=color, lw=width)

label(42, 554, "Three shapes, one peak location", 23, white, mono=False)
label(1158, 552, "POINT CLOUD   /   HRRP      θ = 90°", 12, align="right")
line(42, 514, 1158, 514)

def cloud(ax, points, color):
    # Rotate the view slightly and fit each cloud without stretching either axis.
    x, y, z = points[:, :3].T
    angle = np.deg2rad(12)
    v = -y*np.cos(angle) + z*np.sin(angle)
    depth = y*np.sin(angle) + z*np.cos(angle)
    near = 1 - (depth-depth.min()) / np.ptp(depth)
    scale = max(np.ptp(x), np.ptp(v))
    u = (x - (x.max()+x.min())/2) / scale
    v = (v - (v.max()+v.min())/2) / scale
    xy = np.column_stack([u, v])
    # Only short local triangles are drawn. No extra samples are generated.
    faces = xy[Triangulation(u, v).triangles]
    edges = faces - np.roll(faces, 1, axis=1)
    faces = faces[np.linalg.norm(edges, axis=2).max(axis=1) < .165]
    ax.add_collection(PolyCollection(faces, facecolors=[(*color,.065)],
                                     edgecolors=[(*color,.24)], linewidths=.36))
    order = np.argsort(near)
    rgb = color * (.5 + .5*near[:,None]) + (1-color)*near[:,None]**4*.8
    for size, alpha in [(100,.045),(37,.12),(9,1)]:
        ax.scatter(u[order], v[order], c=rgb[order], s=size*(.45+near[order]),
                   alpha=alpha, linewidths=0)
    ax.set(xlim=(-.56,.56), ylim=(-.56,.56), aspect="equal")
    ax.axis("off")

def profile(ax, signal, color):
    bins = np.arange(144,305)
    a = signal[bins]
    assert np.argmax(signal)==211
    ax.set(xlim=(144,304), ylim=(-.01,1.08))
    ax.axis("off")
    for h in [0,.5,1]:
        ax.axhline(h, color=rule, lw=.55, ls="--" if h else "-")
    for h, tick in [(0,"0"), (1,"1")]:
        ax.text(137,h,tick,color=muted,fontsize=9,ha="right",va="center",family="DejaVu Sans Mono")
    for w, alpha in [(6,.065),(3,.11),(1.15,1)]:
        ax.plot(bins, a, color=color, lw=w, alpha=alpha)
    ax.fill_between(bins, a, color=color, alpha=.14)
    ax.scatter([211],[1],s=23,c=[color],edgecolors=white,linewidths=.8,zorder=5)
    for b in [144,211,304]:
        ax.text(b,-.16,str(b),color=color if b==211 else muted,fontsize=10,
                ha="center",va="center",family="DejaVu Sans Mono")

for i,(key,title,hexcolor) in enumerate([
        ("cone","Cone","#62bdff"), ("cylinder","Cylinder","#53e3c1"),
        ("mix","Cone–cylinder","#ffad69")]):
    row = rows[f"{key}_90_aug0"]
    pc = np.load(root/"pointclouds"/row["pointcloud_filename"], allow_pickle=False)
    signal = np.loadtxt(root/"hrrp"/row["hrrp_filename"], delimiter=",")
    center = 220 + 380*i
    color = np.array(to_rgb(hexcolor))
    label(center,475,title,17,hexcolor,"center",False)
    cloud(fig.add_axes([(center-116)/1200,211/600,232/1200,232/600]),pc,color)
    profile(fig.add_axes([(center-150)/1200,84/600,300/1200,110/600]),signal,color)
    if i: line(center-190,65,center-190,485)

line(42,47,1158,47)
label(42,23,"256 points each   /   Scaled to fit",11)
label(1158,23,"Normalized amplitude   /   Range bins 144–304",11,align="right")
(root/"assets").mkdir(exist_ok=True)
fig.savefig(root/"assets"/"paired-samples.png")

