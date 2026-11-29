"""La gráfica original del Notebook 04 (04_validacion_campana), mejorada para presentar."""
import sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
RAIZ = Path('/Users/diego/Entregable_Reto'); sys.path.append(str(RAIZ))
from src.ternium import estilo, COLORES
estilo()
OUT = Path(__file__).parent; OUT.mkdir(exist_ok=True)
NAR, AZU, GRI = COLORES['naranja'], COLORES['azul'], COLORES['gris']
CLARO = '#cfd4d9'

tab = pd.read_csv(RAIZ / 'resultados/04_validacion_por_campana.csv')
ORDEN = [('M1 controles', 'Solo producto\ny orden'), ('M2 + MC4', '+ MC4*'), ('M3 + Skinpass', '+ Skinpass'),
         ('M4 completo', 'Todo junto'), ('M3 sin operador', 'Skinpass\nsin operador'), ('M3 sin diámetros', 'Skinpass\nsin diámetros')]

fig, axes = plt.subplots(1, 2, figsize=(14, 5.2))
for a, r, nombre in zip(axes, ['ΔBending', 'ΔFuerza'], ['Desviación del BENDING', 'Desviación de la FUERZA']):
    t = tab[tab.respuesta == r].set_index('modelo')
    x = np.array([0, 1, 2, 3, 4.6, 5.6]); w = .38
    facil = [t.loc[m, 'pliegues por programa MC4'] for m, _ in ORDEN]
    dura = [t.loc[m, 'pliegues por campaña'] for m, _ in ORDEN]
    col_dura = [GRI, NAR, AZU, AZU, AZU, AZU]
    alpha = [1, 1, 1, 1, .45, .45]
    a.bar(x - w / 2, facil, w, color=CLARO, label='prueba fácil (campañas ya vistas)')
    for xi, val, c, al in zip(x, dura, col_dura, alpha):
        a.bar(xi + w / 2, val, w, color=c, alpha=al)
        a.text(xi + w / 2, val + (0.6 if val >= 0 else -0.6), f'{val:.0f}' if abs(val) >= 2 else '≈0',
               ha='center', va='bottom' if val >= 0 else 'top', fontsize=10, fontweight='bold', color=c)
    a.axhline(0, color='k', lw=.8)
    a.axvline(3.8, color='#999', lw=.8, ls=':')
    a.text(5.1, a.get_ylim()[1] if False else 0, '', fontsize=8)
    a.set_xticks(x); a.set_xticklabels([e for _, e in ORDEN], fontsize=9)
    a.set_ylabel('cuánto anticipa el modelo (de cada 100)')
    a.set_title(nombre, fontsize=12, fontweight='bold')
    # resaltar el paso del MC4
    d_mc4 = dura[1] - dura[0]
    top = max(dura[0], dura[1], facil[0], facil[1]) + 4
    a.annotate('', xy=(1 + w / 2, top), xytext=(0 + w / 2, top), arrowprops=dict(arrowstyle='->', color=NAR, lw=2))
    a.text(0.5 + w / 2, top + 1, f'el MC4 agrega {d_mc4:+.1f}', ha='center', va='bottom', color=NAR, fontsize=11, fontweight='bold')

axes[0].set_ylim(-8, 32); axes[1].set_ylim(0, 45)
axes[0].text(5.1, 30.5, 'Extra: ¿qué pesa\ndel Skinpass?', ha='center', va='top', fontsize=9, color='#666')
axes[1].text(5.1, 44, 'Extra: ¿qué pesa\ndel Skinpass?', ha='center', va='top', fontsize=9, color='#666')
# resaltar la trampa de memoria en el bending
axes[0].annotate('prueba fácil 24 → estricta 12:\nel modelo memorizaba la campaña', xy=(2 - .19, 23.8), xytext=(-.3, 27), fontsize=8.5, color='#555',
                 va='center', arrowprops=dict(arrowstyle='->', color='#888'))
axes[0].annotate('sin el operador,\nya no anticipa', xy=(4.6 + .19, -2.5), xytext=(4.75, 4), fontsize=8.5, color='#555',
                 arrowprops=dict(arrowstyle='->', color='#888'))
# leyenda
from matplotlib.patches import Patch
fig.legend(handles=[Patch(color=CLARO, label='prueba fácil: campañas que el modelo ya vio'),
                    Patch(color=AZU, label='prueba estricta: campañas nuevas (la que vale)'),
                    Patch(color=NAR, label='prueba estricta, con datos del MC4')],
           loc='upper right', bbox_to_anchor=(.99, .93), ncol=3, fontsize=9, frameon=False)
fig.suptitle('Con los datos del MC4 el modelo casi no mejora; con los del Skinpass, sí',
             x=.01, ha='left', fontsize=13, fontweight='bold')
fig.text(.01, -.03, 'Rollos del mismo producto · enero-octubre 2025 · 581 campañas de rodillo · '
         'cada barra: qué parte de las diferencias entre rollos del mismo producto anticipa el modelo, de 0 a 100\n'
         '* datos del MC4: corona, acuñamiento, errores de espesor y ancho, temperaturas (acabado, enrollado, caída F1→F7, horno) y días de espera · '
         'datos del Skinpass: rodillo (diámetros, corona), posición en la campaña y operador',
         fontsize=8.5, color=GRI)
fig.tight_layout(rect=(0, 0, 1, .88))
fig.savefig(OUT / 'A2_original_mejorada.png'); print('ok')
