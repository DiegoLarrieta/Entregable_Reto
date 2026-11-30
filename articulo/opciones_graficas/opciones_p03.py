"""Más alternativas de gráfica para la lámina 3 (la pregunta que sí podemos responder).
Lee resultados/01_varianza_entre_dentro.csv y data/analitica/base_analitica.parquet."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
RAIZ = Path(__file__).resolve().parents[2]; sys.path.append(str(RAIZ))
from src.ternium import estilo, COLORES
estilo()
OUT = Path(__file__).parent
NAR, AZU, GRI = COLORES['naranja'], COLORES['azul'], COLORES['gris']
v = pd.read_csv(RAIZ / 'resultados/01_varianza_entre_dentro.csv', index_col=0)
dentro = lambda f: 100 * (1 - v.loc[f, 'Producto'])

# ---------- F: dos lados (lo que llega del MC4 / lo que corrige el Skinpass)
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6))
lados = [('Lo que trae el rollo del MC4', NAR, [('Corona (µm)', 'Corona'), ('Acuñamiento (µm)', 'Acuñamiento'),
                                                ('Error T enrollado (°C)', 'Error de temp. de enrollado')]),
         ('Lo que corrige el Skinpass', AZU, [('ΔBending', 'Desviación del bending'), ('ΔFuerza', 'Desviación de la fuerza')])]
for a, (tit, col, filas) in zip(ax, lados):
    vals = [dentro(f) for f, _ in filas]; y = np.arange(len(filas))[::-1]
    a.barh(y, [100] * len(y), color='#e3e6e9', height=.55)
    a.barh(y, vals, color=col, height=.55)
    for yi, val in zip(y, vals):
        a.text(val - 2 if val > 25 else val + 2, yi, f'{val:.0f} %', va='center', ha='right' if val > 25 else 'left',
               color='white' if val > 25 else col, fontsize=15, fontweight='bold')
    a.set_yticks(y); a.set_yticklabels([e for _, e in filas], fontsize=11); a.set_xlim(0, 100); a.set_xticks([])
    a.spines['bottom'].set_visible(False); a.spines['left'].set_visible(False)
    a.set_title(tit, fontsize=13, color=col, fontweight='bold')
    a.set_ylim(-.6, 2.6)
fig.text(.5, .47, '¿explica?', ha='center', fontsize=15, fontweight='bold', color='#333')
fig.text(.5, .40, '→', ha='center', fontsize=26, color='#333')
fig.suptitle('Dentro de un mismo producto, los rollos llegan distintos y el Skinpass corrige distinto: ¿una cosa explica la otra?',
             x=.01, ha='left', fontsize=12.5, fontweight='bold')
fig.text(.01, -.02, 'Cada barra: qué parte de las diferencias entre piezas ocurre entre rollos del MISMO producto (de 100). '
         'La desviación de la fuerza la fija casi toda el producto (84 de 100); por eso comparamos dentro de producto.',
         fontsize=8.5, color=GRI)
fig.tight_layout(rect=(0, 0, 1, .9), w_pad=6)
fig.savefig(OUT / 'P3_F_dos_lados.png'); plt.close(fig)

# ---------- G y H: un producto concreto
d = pd.read_parquet(RAIZ / 'data/analitica/base_analitica.parquet')
a_ = d[(d.pob_A == 1) & (~d.en_prueba)]
prod = a_.producto.value_counts().index[0]
g = a_[a_.producto == prod].dropna(subset=['corona_um', 'delta_bending'])
nombre = prod.replace(' | ', ' · ').replace('(1.5, 2.0]', 'espesor 1.5–2.0 mm')

fig, ax = plt.subplots(2, 1, figsize=(12, 4.8))
rng = np.random.default_rng(0)
for a, (col_, et, un, c) in zip(ax, [('corona_um', 'Corona que trae del MC4', 'µm', NAR),
                                     ('delta_bending', 'Cuánto corrige el bending el Skinpass', 'kN', AZU)]):
    x = g[col_][g[col_].between(g[col_].quantile(.02), g[col_].quantile(.98))]
    a.scatter(x, rng.uniform(-.3, .3, len(x)), s=6, alpha=.35, color=c)
    lo, hi = g[col_].quantile([.1, .9])
    a.axvspan(lo, hi, color=c, alpha=.08)
    a.set_yticks([]); a.spines['left'].set_visible(False); a.set_ylim(-.6, .9)
    a.set_title(f'{et}: 8 de cada 10 rollos entre {lo:.0f} y {hi:+.0f} {un}' if un == 'kN' else
                f'{et}: 8 de cada 10 rollos entre {lo:.0f} y {hi:.0f} {un}', fontsize=11, loc='left', color=c, fontweight='bold')
    a.set_xlabel(un)
fig.suptitle(f'Un mismo producto ({nombre}, {len(g):,} piezas): los rollos llegan distintos y el Skinpass corrige distinto',
             x=.01, ha='left', fontsize=12.5, fontweight='bold')
fig.text(.01, -.03, 'Cada punto es una pieza. La pregunta del proyecto: ¿los rollos con más corona son los que más corrige el Skinpass?',
         fontsize=8.5, color=GRI)
fig.tight_layout(rect=(0, 0, 1, .92), h_pad=2)
fig.savefig(OUT / 'P3_G_un_producto.png'); plt.close(fig)

# H: tres rollos del mismo producto
qs = g['corona_um'].quantile([.1, .5, .9]).values
filas = [g.iloc[(g['corona_um'] - q).abs().argsort().iloc[0]] for q in qs]
fig, a = plt.subplots(figsize=(12, 4.6)); a.axis('off'); a.set_xlim(0, 12); a.set_ylim(0, 4.6)
for i, (r, et) in enumerate(zip(filas, ['Rollo A', 'Rollo B', 'Rollo C'])):
    x0 = .4 + i * 3.9
    a.add_patch(FancyBboxPatch((x0, .4), 3.4, 3.3, boxstyle='round,pad=.05,rounding_size=.2', fc='#f4f6f8', ec='#c9cfd4'))
    a.text(x0 + 1.7, 3.35, et, ha='center', fontsize=15, fontweight='bold', color='#333')
    a.text(x0 + 1.7, 2.75, 'corona que trae del MC4', ha='center', fontsize=10, color=GRI)
    a.text(x0 + 1.7, 2.2, f"{r['corona_um']:.0f} µm", ha='center', fontsize=22, fontweight='bold', color=NAR)
    a.text(x0 + 1.7, 1.55, 'el Skinpass corrigió el bending', ha='center', fontsize=10, color=GRI)
    a.text(x0 + 1.7, .95, f"{r['delta_bending']:+.0f} kN", ha='center', fontsize=22, fontweight='bold', color=AZU)
a.text(6, 4.35, f'Tres rollos del MISMO producto ({nombre}): llegan distintos y se corrigen distinto. ¿Hay relación?',
       ha='center', fontsize=12.5, fontweight='bold')
fig.text(.01, .0, 'Rollos reales de enero-octubre 2025 con corona baja, media y alta (percentiles 10, 50 y 90 del producto).',
         fontsize=8.5, color=GRI)
fig.savefig(OUT / 'P3_H_tres_rollos.png'); plt.close(fig)
print('ok', prod, len(g), [(round(r['corona_um']), round(r['delta_bending'])) for r in filas],
      round(dentro('ΔBending')), round(dentro('Corona (µm)')), round(dentro('ΔFuerza')))
