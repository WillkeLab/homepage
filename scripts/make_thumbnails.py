#!/usr/bin/env python3
"""Generate representative schematic thumbnails for the newly added publications.
Consistent style: deep-navy background, group-style red/green spins, blue accents.
Output: 800x600 PNGs in public/images/publications/.
These are stylized illustrations of each paper's physics (not the published figures).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, FancyArrow
from matplotlib.collections import LineCollection
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "public", "images", "publications")
os.makedirs(OUT, exist_ok=True)

BG = "#0e1a2b"
ACC = "#3ea6e0"
ACC2 = "#6fd0c8"
RED = "#e8433f"
GREEN = "#28c07a"
WHITE = "#eaf2fb"
MUT = "#8fa6bd"

plt.rcParams.update({"font.family": "DejaVu Sans"})

def newfig():
    fig, ax = plt.subplots(figsize=(8, 6), dpi=100)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, 10); ax.set_ylim(0, 7.5)
    ax.axis("off")
    return fig, ax

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), facecolor=BG, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)
    print("wrote", name)

def spin(ax, x, y, up=True, color=RED, s=0.55, lw=3.2):
    ax.add_patch(Circle((x, y), s, color=color, zorder=3, alpha=0.95))
    dy = 1.15 if up else -1.15
    ax.add_patch(FancyArrow(x, y - dy/2, 0, dy, width=0.001, head_width=0.34,
                            head_length=0.34, length_includes_head=True,
                            color=WHITE, zorder=4, lw=lw))

def title(ax, t):
    ax.text(5, 0.35, t, ha="center", va="center", color=MUT, fontsize=12.5,
            style="italic")

# 1. Roadmap on atomically-engineered quantum platforms -----------------------
def roadmap():
    fig, ax = newfig()
    np.random.seed(3)
    nodes = [(1.6, 5.4), (3.3, 6.1), (4.9, 5.0), (6.6, 6.0), (8.2, 5.2),
             (2.6, 3.4), (4.4, 2.7), (6.1, 3.6), (7.8, 2.9)]
    for i, (x, y) in enumerate(nodes):
        for j, (x2, y2) in enumerate(nodes):
            if i < j and (abs(x-x2)+abs(y-y2)) < 3.0:
                ax.plot([x, x2], [y, y2], color=ACC, lw=1.2, alpha=0.4, zorder=1)
    for k, (x, y) in enumerate(nodes):
        c = [RED, GREEN, ACC2][k % 3]
        ax.add_patch(Circle((x, y), 0.42, color=c, zorder=3))
        ax.add_patch(Circle((x, y), 0.42, fill=False, ec=WHITE, lw=1.4, zorder=4))
    ax.annotate("", xy=(9.2, 1.3), xytext=(0.8, 1.3),
                arrowprops=dict(arrowstyle="-|>", color=WHITE, lw=2.5))
    for xx, lbl in [(1.7, "atoms"), (4.7, "molecules"), (7.7, "quantum platforms")]:
        ax.text(xx, 0.85, lbl, ha="center", color=MUT, fontsize=11)
    title(ax, "Roadmap: atomically-engineered quantum platforms")
    save(fig, "roadmap-quantum-platforms.png")

# 2. Single atom ground state orbital through hyperfine anisotropy ------------
def orbital():
    fig, ax = newfig()
    cx, cy = 4.2, 4.2
    th = np.linspace(0, 2*np.pi, 400)
    for ang in [0, np.pi/2]:
        r = 2.2*np.abs(np.cos(th))
        X = cx + r*np.cos(th+ang); Y = cy + r*np.sin(th+ang)*0.62
        ax.fill(X, Y, color=ACC if ang == 0 else ACC2, alpha=0.35, zorder=2)
        ax.plot(X, Y, color=ACC if ang == 0 else ACC2, lw=2, alpha=0.8, zorder=2)
    ax.add_patch(Circle((cx, cy), 0.32, color=RED, zorder=5))
    # angular hyperfine polar inset (right)
    px, py = 8.0, 4.3
    a = np.linspace(0, 2*np.pi, 200)
    rr = 1.1*(0.55 + 0.45*np.cos(2*a)**2)
    ax.plot(px + rr*np.cos(a), py + rr*np.sin(a), color=GREEN, lw=2.4, zorder=3)
    ax.text(px, py-1.7, "A(θ)", ha="center", color=MUT, fontsize=11)
    title(ax, "Ground-state orbital from hyperfine anisotropy")
    save(fig, "ground-state-orbital.png")

# 3. Engineering atomic-scale magnetic fields by Dy single-atom magnets -------
def dyfield():
    fig, ax = newfig()
    cx, cy = 3.4, 4.0
    for r, al in [(0.9, 0.5), (1.5, 0.38), (2.1, 0.26), (2.7, 0.16)]:
        ax.add_patch(Circle((cx, cy), r, fill=False, ec=ACC, lw=1.6, alpha=al, zorder=1))
    ax.add_patch(Circle((cx, cy), 0.5, color="#b06be0", zorder=4))
    ax.add_patch(FancyArrow(cx, cy-0.9, 0, 1.8, width=0.001, head_width=0.3,
                            head_length=0.3, length_includes_head=True, color=WHITE, zorder=5))
    ax.text(cx, cy-1.9, "Dy", ha="center", color=MUT, fontsize=12)
    # sensor atom feeling the field
    sx, sy = 7.2, 4.4
    spin(ax, sx, sy, up=True, color=GREEN, s=0.42)
    ax.annotate("", xy=(sx-0.7, sy), xytext=(cx+2.6, cy+0.2),
                arrowprops=dict(arrowstyle="-|>", color=ACC, lw=2, alpha=0.7,
                                connectionstyle="arc3,rad=-0.25"))
    ax.text(sx, sy-1.5, "sensor spin", ha="center", color=MUT, fontsize=11)
    title(ax, "Atomic-scale magnetic fields from single-atom magnets")
    save(fig, "dysprosium-magnets.png")

# 4. Probing resonating valence bond states in artificial quantum magnets ----
def rvb():
    fig, ax = newfig()
    xs = np.linspace(2.2, 7.8, 4)
    ys = np.linspace(2.6, 5.6, 3)
    pts = [(x, y) for y in ys for x in xs]
    # singlet bonds (ellipse-ish links)
    bonds = [(0,1),(2,3),(4,5),(6,7),(8,9),(10,11)]
    for a, b in bonds:
        x1,y1 = pts[a]; x2,y2 = pts[b]
        ax.plot([x1,x2],[y1,y2], color=ACC2, lw=6, alpha=0.35, solid_capstyle="round", zorder=1)
    for k,(x,y) in enumerate(pts):
        ax.add_patch(Circle((x,y),0.34, color=RED if k%2 else GREEN, zorder=3))
        dy = 0.7 if k%2 else -0.7
        ax.add_patch(FancyArrow(x, y-dy/2, 0, dy, width=0.001, head_width=0.2,
                                head_length=0.2, length_includes_head=True, color=WHITE, zorder=4))
    title(ax, "Resonating valence bond states in quantum magnets")
    save(fig, "rvb-states.png")

# 5. JPCL 2020 Probing magnetism via electronic spin relaxometry (T1) --------
def relaxometry():
    fig, ax = newfig()
    x = np.linspace(0, 9, 300)
    y = 5.6*np.exp(-x/2.6) + 0.8
    ax.plot(x+0.6, y, color=ACC, lw=3, zorder=3)
    ax.fill_between(x+0.6, 0.8, y, color=ACC, alpha=0.15, zorder=2)
    # decorate with flipping spins along curve
    for xi in [0.9, 2.4, 4.4, 7.0]:
        yi = 5.6*np.exp(-(xi-0.6)/2.6)+0.8
        up = xi < 3
        spin(ax, xi, yi+0.2, up=up, color=RED if up else GREEN, s=0.28, lw=2)
    ax.annotate("", xy=(9.7, 0.8), xytext=(0.6, 0.8),
                arrowprops=dict(arrowstyle="-|>", color=WHITE, lw=1.8))
    ax.text(9.4, 1.15, "t", color=MUT, fontsize=12)
    ax.text(0.75, 6.3, "T₁ relaxation", color=MUT, fontsize=11)
    title(ax, "Magnetism probed by electronic spin relaxometry")
    save(fig, "spin-relaxometry.png")

# 6. Tuning single-atom ESR in a vector magnetic field -----------------------
def esr_vector():
    fig, ax = newfig()
    x = np.linspace(0, 10, 500)
    def lor(x0, A, g=0.22): return A*g**2/((x-x0)**2+g**2)
    base = 0.9
    for x0, col, A in [(3.4, ACC2, 3.4), (5.0, ACC, 4.4), (6.6, GREEN, 3.0)]:
        ax.plot(x, base+lor(x0, A), color=col, lw=2.6, zorder=3)
    ax.annotate("", xy=(9.7, base), xytext=(0.4, base),
                arrowprops=dict(arrowstyle="-|>", color=WHITE, lw=1.8))
    ax.text(9.5, base+0.35, "f", color=MUT, fontsize=12)
    # vector B arrows
    for dxy, col in [((0.8,0.5), ACC), ((0.9,-0.2), GREEN), ((0.5,0.9), ACC2)]:
        ax.add_patch(FancyArrow(1.4, 6.3, dxy[0], dxy[1], width=0.02, head_width=0.18,
                                head_length=0.18, length_includes_head=True, color=col, zorder=4))
    ax.text(1.2, 5.4, "B vector", color=MUT, fontsize=11)
    title(ax, "Single-atom ESR in a vector magnetic field")
    save(fig, "esr-vector-field.png")

# 7. Tuning the exchange bias on a single atom (1 mT to 10 T) -----------------
def exchange_bias():
    fig, ax = newfig()
    a=(3.3,4.2); b=(6.7,4.2)
    ax.plot([a[0],b[0]],[a[1],b[1]], color=ACC2, lw=5, alpha=0.4, zorder=1)
    ax.text(5, 4.75, "J", color=WHITE, fontsize=14, ha="center")
    spin(ax, *a, up=True, color=RED, s=0.5)
    spin(ax, *b, up=False, color=GREEN, s=0.5)
    # field axis 1 mT -> 10 T
    ax.annotate("", xy=(9.3,1.4), xytext=(0.7,1.4),
                arrowprops=dict(arrowstyle="-|>", color=WHITE, lw=2))
    ax.text(1.0,1.0,"1 mT", color=MUT, fontsize=11)
    ax.text(8.7,1.0,"10 T", color=MUT, fontsize=11)
    ax.text(5,1.0,"B", color=MUT, fontsize=12, ha="center")
    title(ax, "Tuning the exchange bias on a single atom")
    save(fig, "exchange-bias.png")

# 8. Enhanced quantum coherence via singlet-triplet transitions --------------
def coherence_st():
    fig, ax = newfig()
    # energy levels
    ax.plot([1.2,3.8],[2.3,2.3], color=ACC2, lw=3)   # singlet
    ax.text(0.9,2.3,"S", color=WHITE, fontsize=13, ha="right", va="center")
    for i,yy in enumerate([5.4,4.9,4.4]):
        ax.plot([1.2,3.8],[yy,yy], color=RED, lw=3)
    ax.text(0.9,4.9,"T", color=WHITE, fontsize=13, ha="right", va="center")
    ax.annotate("", xy=(2.5,4.4), xytext=(2.5,2.3),
                arrowprops=dict(arrowstyle="<|-|>", color=WHITE, lw=1.8))
    # coherence oscillation decaying
    x=np.linspace(0,5.4,400)
    y=4.0+1.5*np.exp(-x/3.2)*np.cos(3.2*x)
    ax.plot(x+4.4, y, color=ACC, lw=2.6)
    ax.text(7.2,6.0,"coherent oscillation", color=MUT, fontsize=11, ha="center")
    title(ax, "Enhanced coherence via singlet–triplet transitions")
    save(fig, "singlet-triplet-coherence.png")

# 9. Engineering the eigenstates of coupled spin-1/2 atoms -------------------
def eigenstates():
    fig, ax = newfig()
    # two coupled atoms
    a=(2.6,5.3); b=(4.6,5.3)
    ax.plot([a[0],b[0]],[a[1],b[1]], color=ACC2, lw=5, alpha=0.4)
    spin(ax, *a, up=True, color=RED, s=0.42, lw=2.6)
    spin(ax, *b, up=False, color=GREEN, s=0.42, lw=2.6)
    # hybridized eigenstate ladder on right
    lv=[(6.6,2.6),(6.6,3.6),(6.6,4.6),(6.6,5.6)]
    labels=["|↓↓⟩","|T⟩","|S⟩","|↑↑⟩"]
    for (x,y),lb in zip(lv,labels):
        ax.plot([x,x+2.2],[y,y], color=ACC, lw=3)
        ax.text(x+2.4,y,lb, color=WHITE, fontsize=12, va="center")
    ax.text(7.7,1.9,"engineered eigenstates", color=MUT, fontsize=11, ha="center")
    title(ax, "Eigenstates of coupled spin-½ atoms on a surface")
    save(fig, "coupled-eigenstates.png")

# 10. Atomic-scale magnetic dipolar sensor using ESR -------------------------
def dipolar_sensor():
    fig, ax = newfig()
    # STM tip + sensor spin
    tipx=3.0
    ax.fill([tipx-0.9,tipx+0.9,tipx+0.35,tipx-0.35],[7.3,7.3,5.7,5.7], color="#9fb2c6", zorder=3)
    ax.fill([tipx-0.35,tipx+0.35,tipx],[5.7,5.7,5.0],color="#c9d6e4", zorder=3)
    spin(ax, tipx, 4.2, up=True, color=ACC, s=0.42, lw=2.6)   # sensor
    ax.text(tipx,3.0,"sensor spin", color=MUT, fontsize=11, ha="center")
    # target spin with dipolar field lines
    tx,ty=6.8,3.6
    for r,al in [(0.8,0.5),(1.35,0.32),(1.9,0.2)]:
        ax.add_patch(Circle((tx,ty),r, fill=False, ec=RED, lw=1.4, alpha=al))
    spin(ax, tx, ty, up=False, color=RED, s=0.42, lw=2.6)
    ax.text(tx,ty-1.5,"target spin", color=MUT, fontsize=11, ha="center")
    ax.annotate("", xy=(tx-1.0,ty+0.3), xytext=(tipx+0.6,4.2),
                arrowprops=dict(arrowstyle="-|>", color=ACC2, lw=2, alpha=0.7,
                                connectionstyle="arc3,rad=0.2"))
    title(ax, "Atomic-scale magnetic dipolar sensor via ESR")
    save(fig, "dipolar-sensor.png")

for f in [roadmap, orbital, dyfield, rvb, relaxometry, esr_vector,
          exchange_bias, coherence_st, eigenstates, dipolar_sensor]:
    f()
print("all thumbnails generated")
