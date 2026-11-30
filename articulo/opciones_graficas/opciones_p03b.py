"""Lámina 3, segunda ronda: gráficas que se entiendan solas, con palabras sencillas.
Mensaje único: rollos del mismo producto llegan distintos del MC4 y el Skinpass los corrige distinto;
¿lo primero explica lo segundo?"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon
RAIZ = Path(__file__).resolve().parents[2]; sys.path.append(str(RAIZ))
from src.ternium import estilo, COLORES
estilo()
OUT = Path(__file__).parent
NAR, AZU, GRI, VERDE, ROJO = COLORES['naranja'], COLORES['azul'], COLORES['gris'], '#2e8b57', COLORES['rojo']

d = pd.read_parquet(RAIZ / 'data/analitica/base_analitica.parquet')
a_ = d[(d.pob_A == 1) & (~d.en_prueba)]
prod = a_.producto.value_counts().index[0]
g = a_[a_.producto == prod].dropna(subset=['corona_um', 'delta_bending']).copy()
NOMBRE = 'SAE J403 · C071TM · 1.5–2.0 mm'
c_lo, c_hi = g.corona_um.quantile([.1, .9])
b_lo, b_hi = g.delta_bending.quantile([.1, .9])

def caja(a, x, y, w, h, fc, ec):
    a.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=.02,rounding_size=.25', fc=fc, ec=ec, lw=2))

# ---------- I: lo que no podemos / lo que sí podemos
fig, a = plt.subplots(figsize=(12, 4.8)); a.axis('off'); a.set_xlim(0, 12); a.set_ylim(0, 5)
caja(a, .3, .4, 5.4, 3.9, '#fbeeee', ROJO); caja(a, 6.3, .4, 5.4, 3.9, '#eaf5ee', VERDE)
a.text(3.0, 3.75, '✕  Lo que NO podemos', ha='center', fontsize=17, fontweight='bold', color=ROJO)
a.text(3.0, 2.3, 'Probar recetas nuevas.\n\nCada producto corrió siempre\ncon su misma receta: los datos\nno dicen qué pasaría con otra.',
       ha='center', va='center', fontsize=13, color='#333')
a.text(9.0, 3.75, '✓  Lo que SÍ podemos', ha='center', fontsize=17, fontweight='bold', color=VERDE)
a.text(9.0, 2.3, 'Ver si los rollos que llegan\ndistintos del MC4 son los que\nel Skinpass corrige distinto,\ncomparando el mismo producto.',
       ha='center', va='center', fontsize=13, color='#333')
a.text(6, 4.7, 'Con los datos de 2025 no podemos probar recetas, pero sí podemos hacer esta pregunta', ha='center',
       fontsize=13, fontweight='bold')
fig.savefig(OUT / 'P3_I_no_si.png'); plt.close(fig)

# ---------- J: esquema con tres rollos (corona dibujada) -> Skinpass -> corrección
fig, a = plt.subplots(figsize=(12, 4.8)); a.axis('off'); a.set_xlim(0, 12); a.set_ylim(0, 5)
a.text(6, 4.7, f'Tres rollos del mismo producto ({NOMBRE}): llegan distintos y el Skinpass los corrige distinto',
       ha='center', fontsize=12.5, fontweight='bold')
qs = g.corona_um.quantile([.1, .5, .9]).values
filas = [g.iloc[(g.corona_um - q).abs().argsort().iloc[0]] for q in qs]
for i, r in enumerate(filas):
    y0 = 3.4 - i * 1.3
    cor = r.corona_um
    h = .12 + (cor - 40) / 300  # abombado exagerado para que se vea
    a.add_patch(Polygon([(.4, y0), (1.6, y0 + h), (2.8, y0), (2.8, y0 - .25), (1.6, y0 - .25 - h * .2), (.4, y0 - .25)],
                        closed=True, fc=NAR, ec='none', alpha=.85))
    a.text(3.0, y0 - .05, f'corona {cor:.0f} µm', va='center', fontsize=12, color=NAR, fontweight='bold')
    a.annotate('', xy=(7.1, y0 - .05), xytext=(5.0, y0 - .05), arrowprops=dict(arrowstyle='->', color='#999', lw=1.5))
    a.text(7.3, y0 - .05, f'el Skinpass corrigió el bending {r.delta_bending:+.0f} kN', va='center', fontsize=12,
           color=AZU, fontweight='bold')
a.text(1.6, 4.05, 'Así llega del MC4\n(perfil de la lámina)', ha='center', fontsize=10, color=GRI)
a.text(6.0, 4.05, 'Skinpass', ha='center', fontsize=11, color='#555', fontweight='bold')
a.text(6, .15, '¿Los rollos que llegan con más corona son los que el Skinpass tiene que corregir más?', ha='center',
       fontsize=13, fontweight='bold', color='#333')
fig.savefig(OUT / 'P3_J_esquema_rollos.png'); plt.close(fig)

# ---------- K: dos rangos en unidades reales
fig, a = plt.subplots(figsize=(12, 4.6)); a.axis('off'); a.set_xlim(0, 12); a.set_ylim(0, 4.6)
a.text(6, 4.35, f'En un mismo producto ({NOMBRE}, {len(g):,} rollos):', ha='center', fontsize=13, fontweight='bold')
for y, txt1, lo, hi, un, c in [(3.0, 'La corona con la que llegan del MC4 va de', c_lo, c_hi, 'µm', NAR),
                              (1.6, 'Lo que el Skinpass corrige del bending va de', b_lo, b_hi, 'kN', AZU)]:
    a.text(.4, y + .45, txt1, fontsize=13, color='#333')
    a.add_patch(FancyBboxPatch((.4, y - .35), 11.2, .55, boxstyle='round,pad=.01,rounding_size=.25', fc=c, ec='none', alpha=.18))
    a.text(.7, y - .07, f'{lo:+.0f} {un}' if un == 'kN' else f'{lo:.0f} {un}', va='center', fontsize=18, fontweight='bold', color=c)
    a.text(11.3, y - .07, f'{hi:+.0f} {un}' if un == 'kN' else f'{hi:.0f} {un}', va='center', ha='right', fontsize=18,
           fontweight='bold', color=c)
    a.annotate('', xy=(10.0, y - .07), xytext=(2.4, y - .07), arrowprops=dict(arrowstyle='<->', color=c, lw=2))
a.text(6, .35, 'Mismo producto, rollos muy distintos. ¿Lo de arriba explica lo de abajo?', ha='center', fontsize=13,
       fontweight='bold', color='#333')
fig.text(.01, .0, 'Rango donde caen 8 de cada 10 rollos · enero-octubre 2025', fontsize=8.5, color=GRI)
fig.savefig(OUT / 'P3_K_rangos.png'); plt.close(fig)

# ---------- L: nube de puntos corona vs corrección
s = g[g.corona_um.between(*g.corona_um.quantile([.02, .98])) & g.delta_bending.between(*g.delta_bending.quantile([.02, .98]))]
fig, a = plt.subplots(figsize=(11, 5))
a.scatter(s.corona_um, s.delta_bending, s=10, alpha=.35, color=AZU)
a.axhline(0, color='#999', lw=.8)
a.set_xlabel('corona con la que llega del MC4 (µm)'); a.set_ylabel('cuánto corrige el Skinpass el bending (kN)')
a.set_title(f'Cada punto es un rollo del mismo producto ({NOMBRE})', fontsize=11, loc='left', color='#555')
fig.suptitle('¿Los rollos que llegan con más corona son los que el Skinpass corrige más?', x=.01, ha='left',
             fontsize=13, fontweight='bold')
fig.tight_layout(rect=(0, 0, 1, .93))
fig.savefig(OUT / 'P3_L_nube.png'); plt.close(fig)

# ---------- M: corona baja / media / alta -> corrección típica
g['grupo'] = pd.qcut(g.corona_um, 3, labels=['corona baja', 'corona media', 'corona alta'])
res = g.groupby('grupo', observed=True).agg(c=('corona_um', 'median'), med=('delta_bending', 'median'),
                                             p25=('delta_bending', lambda x: x.quantile(.25)),
                                             p75=('delta_bending', lambda x: x.quantile(.75)))
fig, a = plt.subplots(figsize=(11, 4.8))
x = np.arange(3)
a.bar(x, res.p75 - res.p25, bottom=res.p25, color=AZU, alpha=.25, width=.5)
a.scatter(x, res.med, s=160, color=AZU, zorder=3)
for xi, (_, r) in zip(x, res.iterrows()):
    a.text(xi + .3, r.med, f'{r.med:+.0f} kN', va='center', fontsize=13, fontweight='bold', color=AZU)
a.set_xticks(x); a.set_xticklabels([f'{i}\n(~{r.c:.0f} µm)' for i, r in res.iterrows()], fontsize=11)
a.axhline(0, color='#999', lw=.8); a.set_xlim(-.5, 2.8); a.set_ylim(res.p25.min() - 15, max(res.p75.max(), 0) + 15)
a.set_ylabel('cuánto corrige el Skinpass el bending (kN)')
fig.suptitle('Separamos los rollos de un mismo producto por la corona con la que llegan: ¿cambia cuánto se corrige?',
             x=.01, ha='left', fontsize=12.5, fontweight='bold')
fig.text(.01, -.02, f'{NOMBRE} · punto: rollo típico · barra: la mitad central de los rollos · enero-octubre 2025',
         fontsize=8.5, color=GRI)
fig.tight_layout(rect=(0, 0, 1, .93))
fig.savefig(OUT / 'P3_M_tres_grupos.png'); plt.close(fig)
print('ok', [(round(r.corona_um), round(r.delta_bending)) for r in filas], round(c_lo), round(c_hi), round(b_lo), round(b_hi),
      res.round(0).to_dict('index'))
