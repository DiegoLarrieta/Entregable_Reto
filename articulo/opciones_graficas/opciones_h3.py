"""Opciones de gráfica para el Hallazgo 3 (peso). Lee data/analitica/base_analitica.parquet."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
RAIZ = Path('/Users/diego/Entregable_Reto'); sys.path.append(str(RAIZ))
from src.ternium import estilo, COLORES
estilo()
OUT = Path(__file__).parent; OUT.mkdir(exist_ok=True)
NAR, AZU, GRI, ROJ, CLARO = COLORES['naranja'], COLORES['azul'], COLORES['gris'], COLORES['rojo'], '#d9dde1'

d = pd.read_parquet(RAIZ / 'data/analitica/base_analitica.parquet')
tr = d[~d['en_prueba']]; te = d[d['en_prueba']]
def grupo(x, exc, div):
    m = (x['excede_peso_orden'] == exc) & (x['dividido'] == div)
    return int(m.sum()), int(x.loc[m, 'ret_peso_mas'].sum())
n_nd, r_nd = grupo(tr, 1, 0); n_d, r_d = grupo(tr, 1, 1)
t_nd, t_d = 100 * r_nd / n_nd, 100 * r_d / n_d
m_nd, mr_nd = grupo(te, 1, 0); m_d, mr_d = grupo(te, 1, 1)
evitables = r_nd - n_nd * r_d / n_d
ton = tr.loc[(tr.excede_peso_orden == 1) & (tr.dividido == 0) & (tr.ret_peso_mas == 1), 'peso_entrada_t'].sum() * (1 - (r_d / n_d) / (r_nd / n_nd))
TIT = 'Los rollos que exceden el peso de su orden y no se dividen se retienen casi la mitad de las veces'
PIE = 'Retención por exceso de peso (PESO +) · piezas del Skinpass, enero-octubre 2025'
def cierre(fig, nombre, pie=PIE):
    fig.text(.01, -.03, pie, fontsize=8.5, color=GRI); fig.savefig(OUT / f'{nombre}.png'); plt.close(fig)

# ---------- H3-B: dos barras grandes con conteos y la oportunidad
fig, a = plt.subplots(figsize=(11, 4.6))
y = [1, 0]; vals = [t_nd, t_d]; cols = [ROJ, AZU]
a.barh(y, vals, color=cols, height=.55)
a.text(t_nd + 1, 1, f'{t_nd:.1f} %', va='center', fontsize=24, fontweight='bold', color=ROJ)
a.text(t_d + 1, 0, f'{t_d:.1f} %', va='center', fontsize=24, fontweight='bold', color=AZU)
a.set_yticks(y); a.set_yticklabels([f'Exceden su orden y\nNO se dividen\n({r_nd:,} retenidas de {n_nd:,})',
                                    f'Exceden su orden y\nSÍ se dividen\n({r_d:,} retenidas de {n_d:,})'], fontsize=11)
a.set_xlim(0, 75); a.set_xticks([0, 25, 50, 75]); a.set_xticklabels(['0 %', '25 %', '50 %', '75 %'])
a.set_xlabel('% de piezas retenidas por exceso de peso')
a.text(74, .5, f'Oportunidad: hasta ~{round(evitables, -1):,.0f} retenciones\ny ~{round(ton, -2):,.0f} t evitables en 10 meses',
       ha='right', va='center', fontsize=12, color='#333', fontweight='bold',
       bbox=dict(boxstyle='round,pad=.5', fc='#fff4e5', ec=NAR))
fig.suptitle(TIT, x=.01, ha='left', fontsize=13, fontweight='bold')
fig.tight_layout(rect=(0, 0, 1, .93))
cierre(fig, 'H3_B_dos_barras', PIE + f' · en noviembre-diciembre se repitió: {100*mr_nd/m_nd:.1f} % contra {100*mr_d/m_d:.1f} %')

# ---------- H3-C: de cada 100 rollos (dos cuadrículas)
fig, ax = plt.subplots(1, 2, figsize=(11, 5.2))
for a, (tasa, col, tit) in zip(ax, [(t_nd, ROJ, 'Si NO se divide'), (t_d, AZU, 'Si SÍ se divide')]):
    k = int(round(tasa))
    for i in range(100):
        f, c = divmod(i, 10)
        a.add_patch(Rectangle((c, 9 - f), .86, .86, color=col if i < k else CLARO))
    a.set_xlim(-.2, 10); a.set_ylim(-.3, 10.2); a.set_aspect('equal'); a.axis('off')
    txt = f'{k} de cada 100 se retienen' if k >= 1 else 'menos de 1 de cada 100 se retiene'
    a.set_title(f'{tit}\n{txt}', fontsize=13, color=col, fontweight='bold', loc='center')
fig.suptitle('De cada 100 rollos que exceden el peso de su orden…', x=.01, ha='left', fontsize=13, fontweight='bold')
fig.tight_layout(rect=(0, 0, 1, .93))
cierre(fig, 'H3_C_cuadriculas', PIE + f' · {t_nd:.1f} % contra {t_d:.1f} % · noviembre-diciembre: {100*mr_nd/m_nd:.1f} % contra {100*mr_d/m_d:.1f} %')

# ---------- H3-D: pocos rollos, casi todas las retenciones
fig, a = plt.subplots(figsize=(11, 3.8))
tot_n, tot_r = n_nd + n_d, r_nd + r_d
for yi, (a1, a2, et) in zip([1, 0], [(n_d, n_nd, 'Rollos que exceden\nsu orden'), (r_d, r_nd, 'Retenciones por\nexceso de peso')]):
    p1, p2 = 100 * a1 / (a1 + a2), 100 * a2 / (a1 + a2)
    a.barh(yi, p1, color=AZU, height=.55); a.barh(yi, p2, left=p1, color=ROJ, height=.55)
    for x0, w, col, et in [(0, p1, AZU, 'se dividen'), (p1, p2, ROJ, 'no se dividen')]:
        if w >= 15:
            a.text(x0 + w / 2, yi, f'{et}\n{w:.0f} %', ha='center', va='center', color='white', fontsize=11, fontweight='bold')
        else:
            a.text(x0 + w / 2, yi + .36, f'{et}: {w:.0f} %', ha='center', va='bottom', color=col, fontsize=11, fontweight='bold')
a.set_yticks([1, 0]); a.set_yticklabels(['Rollos que exceden\nsu orden', 'Retenciones por\nexceso de peso'], fontsize=11)
a.set_ylim(-.5, 1.75); a.set_xlim(0, 100); a.set_xticks([]); a.spines['bottom'].set_visible(False); a.spines['left'].set_visible(False)
fig.suptitle(f'Solo 1 de cada 10 rollos que exceden su orden no se divide, pero genera el {100*r_nd/tot_r:.0f} % de las retenciones',
             x=.01, ha='left', fontsize=13, fontweight='bold')
fig.tight_layout(rect=(0, 0, 1, .9))
cierre(fig, 'H3_D_pocos_muchos', PIE + f' · {n_nd:,} de {tot_n:,} rollos no se dividieron y generaron {r_nd:,} de {tot_r:,} retenciones')
print('ok', n_nd, r_nd, round(t_nd, 2), n_d, r_d, round(t_d, 2), m_nd, mr_nd, m_d, mr_d, round(evitables), round(ton), round(100*r_nd/tot_r, 1), round(100*n_nd/tot_n, 1))
