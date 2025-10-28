# app.py - Generative Sakura Poster (Streamlit version)
import io
import random
import math
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
import csv

def load_palette_from_csv(filename='palette.csv'):
    colors = []
    try:
        with open(filename, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                colors.append((float(row['R']), float(row['G']), float(row['B'])))
    except Exception:
        colors = [
            (1.0, 0.9, 0.95),
            (1.0, 0.8, 0.9),
            (1.0, 0.7, 0.85),
            (1.0, 0.6, 0.8),
            (0.95, 0.75, 0.85),
            (0.98, 0.85, 0.9)
        ]
    return colors

def blob(center=(0.5, 0.5), r=0.3, points=200, wobble=0.30):
    angles = np.linspace(0, 2*math.pi, points)
    radii = r * (1 + wobble*(np.random.rand(points)-0.5))
    x = center[0] + radii * np.cos(angles)
    y = center[1] + radii * np.sin(angles)
    return x, y

def make_sakura_figure(seed=None, n_layers=12, wobble_range=(0.05,0.25), rr_range=(0.15,0.20), palette_csv='palette.csv'):
    if seed is not None:
        random.seed(int(seed))
        np.random.seed(int(seed))
    else:
        random.seed()
        np.random.seed()

    palette = load_palette_from_csv(palette_csv)
    fig, ax = plt.subplots(figsize=(7,10))
    ax.axis('off')
    ax.set_facecolor((0.98,0.97,0.96))

    for i in range(n_layers):
        cx, cy = random.random(), random.random()
        rr = random.uniform(rr_range[0], rr_range[1])
        x, y = blob(center=(cx, cy), r=rr, wobble=random.uniform(wobble_range[0], wobble_range[1]))
        color = random.choice(palette)
        alpha = random.uniform(0.4, 0.9)
        ax.fill(x, y, color=color, alpha=alpha, edgecolor=(0,0,0,0))

    ax.text(0.05, 0.95, "Generative Sakura Poster", fontsize=18, weight='bold', transform=ax.transAxes)
    ax.text(0.05, 0.91, "Week 2 • Arts & Advanced Big Data", fontsize=11, transform=ax.transAxes)
    ax.set_xlim(0,1)
    ax.set_ylim(0,1)
    plt.tight_layout()
    return fig

# Streamlit UI
st.set_page_config(page_title="Generative Sakura Poster", layout="centered")
st.title("Generative Sakura Poster 🌸")

st.sidebar.header("Parameters")
seed = st.sidebar.text_input("Random seed (empty = random)", value="10")
n_layers = st.sidebar.slider("Number of layers", 4, 40, 12)
wobble_min = st.sidebar.slider("Wobble min", 0.00, 0.50, 0.05, step=0.01)
wobble_max = st.sidebar.slider("Wobble max", 0.00, 0.50, 0.25, step=0.01)
rr_min = st.sidebar.slider("Blob size min", 0.05, 0.5, 0.15, step=0.01)
rr_max = st.sidebar.slider("Blob size max", 0.05, 0.5, 0.20, step=0.01)

if st.sidebar.button("Generate"):
    fig = make_sakura_figure(seed=seed if seed.strip()!="" else None,
                             n_layers=n_layers,
                             wobble_range=(wobble_min, wobble_max),
                             rr_range=(rr_min, rr_max))
    st.pyplot(fig)

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=300, bbox_inches='tight')
    buf.seek(0)
    st.download_button(
        label="Download PNG",
        data=buf,
        file_name="generative_sakura.png",
        mime="image/png"
    )

st.markdown("---")
st.markdown("Change the seed or sliders, then click **Generate** to create your poster.")
