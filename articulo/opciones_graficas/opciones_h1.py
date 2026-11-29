"""Opciones de gráfica para el Hallazgo 1. Solo lee resultados/04_validacion_por_campana.csv."""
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
NAR, AZU, GRI, CLARO = COLORES['naranja'], COLORES['azul'], COLORES['gris'], '#d9dde1'

t = pd.read_csv(RAIZ / 'resultados/04_validacion_por_campana.csv').set_index(['respuesta', 'modelo'])['pliegues por campaña']
def v(r, m): return t[(r, m)]
B0, F0 = v('ΔBending', 'M1 controles'), v('ΔFuerza', 'M1 controles')
B_MC4, B_SKP = v('ΔBending', 'M2 + MC4') - B0, v('ΔBending', 'M3 + Skinpass') - B0
F_MC4, F_SKP = v('ΔFuerza', 'M2 + MC4') - F0, v('ΔFuerza', 'M3 + Skinpass') - F0
B_ALL = v('ΔBending', 'M4 completo') - B0; F_ALL = v('ΔFuerza', 'M4 completo') - F0
B_SKP2, F_SKP2 = B_ALL - B_MC4, F_ALL - F_MC4
PIE = 'Rollos del mismo producto · calificado con campañas de rodillo que el modelo no vio (581) · enero-octubre 2025'
TIT = 'Lo que trae el rollo del MC4 casi no ayuda a anticipar cuánto corrige el Skinpass'

def cierre(fig, nombre, pie=PIE):
    fig.text(0.01, -0.03, pie, fontsize=8.5, color=GRI)
    fig.savefig(OUT / f'{nombre}.png'); plt.close(fig)

# ---------- B: solo bending, grande, fuerza como frase
fig, a = plt.subplots(figsize=(11, 4.4))
etiq = ['+ datos del MC4\n(corona, acuñamiento, errores de\nespesor y ancho, temperaturas, espera)', '+ datos del Skinpass\n(rodillo, campaña, operador)']
vals = [B_MC4, B_SKP]; y = [1, 0]
a.barh(y, vals, color=[NAR, AZU], height=.55)
for yi, val, c in zip(y, vals, [NAR, AZU]):
    a.text(val + .3, yi, f'+{val:.1f}', va='center', fontsize=22, fontweight='bold', color=c)
a.set_yticks(y); a.set_yticklabels(etiq, fontsize=11); a.set_xlim(0, 17); a.axvline(0, color='k', lw=.8)
a.set_xlabel('puntos que mejora la predicción del bending (de cada 100)')
a.text(16.8, .5, f'En la fuerza pasa lo mismo:\nel MC4 agrega solo {F_MC4:.1f} puntos', ha='right', va='center', fontsize=11, color=GRI)
fig.suptitle(TIT, x=.01, ha='left', fontsize=13, fontweight='bold')
fig.text(.01, .86, 'Desviación del bending (real − programado). Sin MC4 ni Skinpass, el modelo anticipa ≈0 de 100.', fontsize=10, color='#444')
fig.tight_layout(rect=(0, 0, 1, .86)); cierre(fig, 'B_solo_bending')

# ---------- C: barra de 0 a 100 (apilada)
fig, a = plt.subplots(figsize=(12, 3.6))
filas = [('Bending', [(0, GRI, 'base'), (B_MC4, NAR, 'MC4'), (B_SKP2, AZU, 'Skinpass')]),
         ('Fuerza', [(F0, GRI, 'base'), (F_MC4, NAR, 'MC4'), (F_SKP2, AZU, 'Skinpass')])]
for yi, (nombre, segs) in zip([1, 0], filas):
    x = 0
    for val, c, n in segs:
        a.barh(yi, val, left=x, color=c, height=.5); x += val
    a.barh(yi, 100 - x, left=x, color=CLARO, height=.5)
    a.text(x + 1, yi, f'sin anticipar: {100 - x:.0f} de 100', va='center', fontsize=10, color='#555')
a.annotate(f'MC4: +{B_MC4:.1f}', xy=(B_MC4 / 2, 1.25), xytext=(4, 1.62), color=NAR, fontsize=11, fontweight='bold',
           arrowprops=dict(arrowstyle='->', color=NAR))
a.text(B_MC4 + B_SKP2 / 2, 1, f'Skinpass\n+{B_SKP2:.0f}', ha='center', va='center', color='white', fontsize=10, fontweight='bold')
a.text(F0 / 2, 0, f'base: {F0:.0f}', ha='center', va='center', color='white', fontsize=10, fontweight='bold')
a.text(F0 + F_MC4 + F_SKP2 / 2, -.42, f'Skinpass +{F_SKP2:.0f}', ha='center', va='top', color=AZU, fontsize=10, fontweight='bold')
a.annotate(f'MC4: +{F_MC4:.1f}', xy=(F0 + F_MC4 / 2, .25), xytext=(F0 - 6, .68), color=NAR, fontsize=11, fontweight='bold',
           arrowprops=dict(arrowstyle='->', color=NAR))
a.set_yticks([1, 0]); a.set_yticklabels(['Desviación\ndel bending', 'Desviación\nde la fuerza'], fontsize=11)
a.set_xlim(0, 100); a.set_ylim(-.9, 1.85); a.set_xlabel('de cada 100 partes de variación entre rollos del mismo producto')
a.spines['left'].set_visible(False)
fig.suptitle(TIT, x=.01, ha='left', fontsize=13, fontweight='bold'); fig.tight_layout(rect=(0, 0, 1, .93))
cierre(fig, 'C_barra_100', PIE + ' · base = producto, espesor, ancho, peso · el Skinpass se suma después del MC4')

# ---------- D: escalera acumulada (base -> + MC4 -> + Skinpass)
fig, ax = plt.subplots(1, 2, figsize=(12, 4.3), sharey=True)
for a, r, nombre, base in zip(ax, ['ΔBending', 'ΔFuerza'], ['Desviación del bending', 'Desviación de la fuerza'], [B0, 0]):
    ys = [v(r, 'M1 controles') - base, v(r, 'M2 + MC4') - base, v(r, 'M4 completo') - base]
    pasos = ['solo producto\ny orden', '+ MC4', '+ Skinpass\n(todo junto)']
    for k in range(2):
        a.plot([k, k + 1], [ys[k], ys[k + 1]], color=[NAR, AZU][k], lw=3, zorder=1)
        d = ys[k + 1] - ys[k]
        a.text(k + .5, (ys[k] + ys[k + 1]) / 2 + 2.5, f'{d:+.1f}', ha='center', fontsize=13, fontweight='bold', color=[NAR, AZU][k])
    a.scatter(range(3), ys, s=150, color=[GRI, NAR, AZU], zorder=2)
    for k, q in enumerate(ys):
        a.text(k, q - 4.5, '≈0' if abs(q) < 1 else f'{q:.0f}', ha='center', fontsize=12, color='#333')
    a.set_xticks(range(3)); a.set_xticklabels(pasos, fontsize=10); a.set_xlim(-.4, 2.4); a.set_ylim(-7, 40)
    a.set_title(nombre, fontsize=11)
ax[0].set_ylabel('cuánto anticipa el modelo (de 100)')
fig.suptitle(TIT, x=.01, ha='left', fontsize=13, fontweight='bold'); fig.tight_layout(rect=(0, 0, 1, .93))
cierre(fig, 'D_escalera')

# ---------- E: cuadrícula de 100 (waffle), solo bending
fig, a = plt.subplots(figsize=(11, 5))
n_mc4, n_skp = int(round(B_MC4)), int(round(B_SKP2))
cols = [NAR] * n_mc4 + [AZU] * n_skp + [CLARO] * (100 - n_mc4 - n_skp)
for k, c in enumerate(cols):
    fila, col = divmod(k, 10)
    a.add_patch(Rectangle((col, 9 - fila), .88, .88, color=c))
a.set_xlim(-.2, 24); a.set_ylim(-.3, 10.2); a.set_aspect('equal'); a.axis('off')
a.text(11, 9.3, 'De cada 100 partes de variación\ndel bending entre rollos del mismo producto:', fontsize=12, va='top')
a.add_patch(Rectangle((11, 6.6), .7, .7, color=NAR)); a.text(12, 6.95, f'{n_mc4} la anticipa el MC4', fontsize=13, va='center', color=NAR, fontweight='bold')
a.add_patch(Rectangle((11, 5.4), .7, .7, color=AZU)); a.text(12, 5.75, f'{n_skp} la anticipa el Skinpass', fontsize=13, va='center', color=AZU, fontweight='bold')
a.add_patch(Rectangle((11, 4.2), .7, .7, color=CLARO)); a.text(12, 4.55, f'{100 - n_mc4 - n_skp} no se pueden anticipar\ncon lo que se mide hoy', fontsize=12, va='center', color='#555')
a.text(11, 2.4, f'En la fuerza, el MC4 agrega {F_MC4:.1f} de 100.', fontsize=11, color=GRI)
fig.suptitle(TIT, x=.01, ha='left', fontsize=13, fontweight='bold'); fig.tight_layout(rect=(0, 0, 1, .93))
cierre(fig, 'E_cuadricula')
print('ok', round(B_SKP2,2), round(F_SKP2,2), round(F_MC4,2)); print('ok', sorted(p.name for p in OUT.iterdir()), round(B_MC4, 2), round(B_SKP, 2), round(F0, 1), round(F_MC4, 2), round(F_SKP, 2))
