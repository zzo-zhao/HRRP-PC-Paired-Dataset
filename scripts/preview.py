"""Run python scripts/preview.py from a checkout with numpy and matplotlib."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

root = Path(__file__).resolve().parents[1]
with (root/'metadata.csv').open(encoding='utf-8-sig') as f:
    rows = {r['sample_id']: r for r in csv.DictReader(f)}
bg, ink, muted, blue = '#f6f9fc', '#102f46', '#486780', '#006ba6'
colors = LinearSegmentedColormap.from_list('depth',['#a4dade','#008c91','#064365'])
fig = plt.figure(figsize=(12,6.2), facecolor=bg)
fig.text(.044,.905,'HRRP  /  Point cloud',size=21,weight='bold',color=ink)
fig.text(.954,.91,'SIMULATED TARGETS     /     θ = 45°     /     AUG 0',size=10,ha='right',color=muted)
for i,(key,title) in enumerate([('cone','Cone'),('cylinder','Cylinder'),('mix','Cone–cylinder')]):
    row = rows[f'{key}_45_aug0']
    x,y,z = np.load(root/'pointclouds'/row['pointcloud_filename'],allow_pickle=False)[:,:3].T
    signal = np.loadtxt(root/'hrrp'/row['hrrp_filename'],delimiter=',')
    left = .058 + i*.317
    fig.text(left+.13,.815,title,ha='center',color=ink,weight='bold',size=14)
    ax = fig.add_axes([left,.432,.26,.35])
    order = np.argsort(z)
    ax.scatter(x[order],y[order],c=z[order],vmin=-.45,vmax=.75,s=16,cmap=colors,linewidths=0)
    ax.set(xlim=(-1.1,1.1),ylim=(-1.08,1.08),aspect='equal')
    ax.axis('off')
    ax = fig.add_axes([left,.175,.26,.22],facecolor=bg)
    ax.plot(signal,color=blue,lw=1.15)
    ax.fill_between(np.arange(len(signal)),signal,color=blue,alpha=.12)
    ax.set(xlim=(0,511),ylim=(0,1.05),xticks=[0,128,256,384,511],yticks=[0,.5,1])
    ax.grid(axis='y',color='#d5e1ea',lw=.8)
    ax.tick_params(length=0,labelsize=9,colors=muted,pad=5)
    ax.spines[:].set_visible(False)
fig.text(.5,.045,'Top    XY projection, shaded by depth (Z)           /           Bottom    HRRP amplitude by range bin',color=muted,ha='center',size=11)
(root/'assets').mkdir(exist_ok=True)
fig.savefig(root/'assets'/'paired-samples.png',dpi=160)
