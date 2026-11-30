"""Lámina 3: rollos del mismo producto llegan distintos del MC4 y el Skinpass los corrige distinto; ¿coinciden?
Cada columna es un rollo real; cada fila, una variable. Más oscuro = valor más alto dentro de la fila."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
RAIZ = Path(__file__).resolve().parents[2]; sys.path.append(str(RAIZ))
from src.ternium import estilo, COLORES
estilo()
OUT = Path(__file__).parent
NAR, AZU = COLORES['naranja'], COLORES['azul']

d = pd.read_parquet(RAIZ / 'data/analitica/base_analitica.parquet')
a_ = d[(d.pob_A == 1) & (~d.en_prueba)]
prod = a_.producto.value_counts().index[0]
FILAS = [('corona_um', 'Corona', 'µm', NAR), ('acunamiento_um', 'Acuñamiento', 'µm', NAR),
         ('error_t_enrollado_c', 'Error de temp.\nde enrollado', '°C', NAR),
         ('delta_bending', 'Corrección\ndel bending', 'kN', AZU)]
g = a_[a_.producto == prod].dropna(subset=[f for f, *_ in FILAS])
g = g[np.all([g[f].between(*g[f].quantile([.05, .95])) for f, *_ in FILAS], axis=0)]
m = g.sample(14, random_state=7).reset_index(drop=True)

fig, a = plt.subplots(figsize=(13, 4.9))
ys = [3.0, 2.0, 1.0, -0.4]
for (f, et, un, col), y in zip(FILAS, ys):
    cmap = LinearSegmentedColormap.from_list('c', ['#ffffff', col])
    nrm = Normalize(g[f].quantile(.05), g[f].quantile(.95))
    for i, v in enumerate(m[f]):
        v = float(np.round(v)) + 0.0
        c = cmap(.12 + .88 * nrm(v))
        a.add_patch(plt.Rectangle((i, y - .42), .92, .84, color=c))
        a.text(i + .46, y, f'{v:+.0f}' if f in ('delta_bending', 'error_t_enrollado_c', 'acunamiento_um') else f'{v:.0f}',
               ha='center', va='center', fontsize=10.5, fontweight='bold',
               color='white' if nrm(v) > .55 else '#333')
    a.text(-.25, y, f'{et} ({un})', ha='right', va='center', fontsize=11)
a.text(-.25, 3.75, 'LO QUE TRAE DEL MC4', ha='right', fontsize=10, color=NAR, fontweight='bold')
a.text(-.25, .35, 'LO QUE CORRIGE EL SKINPASS', ha='right', fontsize=10, color=AZU, fontweight='bold')
a.axhline(.3, xmin=0, xmax=1, color='#999', lw=1, ls=':')
for i in range(len(m)):
    a.text(i + .46, 3.75, f'R{i + 1}', ha='center', fontsize=9, color='#888')
a.set_xlim(-4.2, len(m) + .1); a.set_ylim(-1.0, 4.1); a.axis('off')
fig.suptitle('14 rollos del mismo producto: llegan distintos del MC4 y el Skinpass los corrige distinto. ¿Coinciden?',
             x=.01, ha='left', fontsize=13, fontweight='bold')
fig.text(.01, .01, 'SAE J403 · C071TM · 1.5–2.0 mm · rollos reales de enero-octubre 2025 tomados al azar · '
         'en cada fila, más oscuro = valor más alto', fontsize=8.5, color='#888')
fig.tight_layout(rect=(0, .03, 1, .93))
fig.savefig(OUT / 'P3_N_rollos_columnas.png'); plt.close(fig)
print('ok', len(g))
