# Presentación final (15 minutos): versión para presentar

Versión visual: subpágina «Presentación» del artifact. Lenguaje sencillo; cada lámina trae guion, por qué se planteó así y de dónde sale cada dato.

## Palabras que vamos a usar

- **MC4 (Molino Caliente 4):** La línea donde se lamina el rollo en caliente. Es lo que el rollo "trae" al llegar al Skinpass: corona, espesor, temperaturas.
- **Skinpass:** La línea que le da al rollo un último paso en frío para dejarlo plano y con la elongación pedida.
- **Preset:** Lo que el sistema programa antes de que pase la pieza (fuerza, bending, tensiones). La "receta".
- **Fuerza y bending:** La fuerza con la que el rodillo aprieta la lámina y la flexión que se le da al rodillo para compensar la forma. Se miden en kN.
- **Desviación:** Lo real menos lo programado. Mide cuánto tuvo que corregir el Skinpass.
- **Campaña de rodillo:** Todas las piezas que pasan con el mismo par de rodillos de trabajo, desde que se instala hasta que se cambia.
- **Retención:** Pieza que no se libera. Puede ser por un defecto físico (forma, superficie, bordes) o administrativa (peso fuera de la orden).
- **Mismo producto:** Misma norma, grado, familia (PRAM) y rango de espesor. Comparamos rollos dentro de un mismo producto.

## 1 · Portada (30 s)
**¿Conviene ajustar la receta del Skinpass según cómo llega el rollo del Molino Caliente?**

Lo que encontramos en un año de producción (2025) y lo que proponemos probar en planta
Francisco Vaquera · Armando Calzada · María José Vital · Luis Diego Dominguez · Tec de Monterrey · Socio formador: Ternium Pesquería

**Guion (lo que decimos):**

> Buenos días. Somos el equipo del reto MC4–Skinpass.
>
> Les adelantamos la respuesta: con los datos de 2025, la forma en que llega el rollo del Molino Caliente explica muy poco de lo que pasa en el Skinpass. Donde sí encontramos una oportunidad clara es en el peso de los rollos y en el inicio de cada campaña de rodillo.
>
> En los próximos 15 minutos les mostramos por qué lo creemos, qué no podemos afirmar todavía y qué proponemos probar.

*Por qué la planteamos así:* Abrimos con la pregunta tal como la entiende la planta y damos la respuesta desde el primer minuto. La guía del curso pide que el público sepa a dónde vamos antes de ver los detalles.

*De dónde sale:* Pregunta: reto planteado por Ternium (entrega 1) y Propuesta de Validación Metodológica. Respuesta: síntesis de los notebooks 04 a 09.

## 2 · De dónde viene el problema (1:30)
**Ternium nos preguntó qué ajustes del Skinpass dan la mejor calidad según cómo llega cada rollo**

- **4,415** piezas retenidas en el Skinpass en 2025 (82,510 t)
- **41 %** de lo retenido fue por peso fuera de la orden, no por un defecto del acero
- **57,099** piezas del Skinpass que pudimos unir con su rollo del MC4 (97 %)

**Guion (lo que decimos):**

> La pregunta original de Ternium fue: dado un producto y la condición con la que llega, ¿qué combinación de bending, elongación, fuerza, tensión y velocidad da la mejor calidad?
>
> Detrás de esa pregunta hay un costo real: en 2025 se retuvieron 4,415 piezas en el Skinpass, más de 82 mil toneladas.
>
> Cuando revisamos por qué se retenían, nos llevamos una sorpresa: el 41 % de lo retenido no fue por un defecto del acero, sino porque el rollo pesaba más o menos de lo que pedía la orden. Por eso, desde el principio, separamos esas retenciones administrativas de los defectos físicos.
>
> Para responder unimos cada pieza del Skinpass con el rollo del Molino Caliente del que salió. Lo logramos en el 97 % de los casos.

*Por qué la planteamos así:* El problema no lo inventamos: es la pregunta que Ternium planteó al inicio del reto. Las cifras de retención vienen de la Propuesta de Validación Metodológica, y las comprobamos una por una contra los datos (todas coinciden). Mostramos el 41 % porque cambia la forma de ver el problema: no todo lo retenido es un problema de calidad.

*De dónde sale:* Pregunta: reto de Ternium (docs/entregas/entrega1). 4,415 piezas, 82,510 t y 1,846 piezas por peso: Propuesta metodológica, comprobadas en el Notebook 00 (resultados/00_cifras_propuesta.csv). 57,099 piezas unidas: Notebook 00.

## 3 · La pregunta que sí podemos responder (1:00)
**Los datos históricos no permiten probar recetas nuevas, pero sí medir cuánto de lo que pasa en el Skinpass ya venía del MC4**

- Comparamos rollos del mismo producto, para que el producto no confunda los resultados
- A. Esfuerzo: cuánto se aleja la fuerza y el bending reales de lo programado (el preset)
- B. Defectos: cuántas piezas se retienen por un defecto físico, aparte de las de peso
- Si lo que viene del MC4 explica mucho, vale la pena ajustar la receta según el MC4; si explica poco, no

**Guion (lo que decimos):**

> ¿Por qué no respondimos directamente "cuál es la mejor receta"? Porque en la historia cada producto siempre corrió con su receta. Nunca se probaron recetas distintas para un mismo producto, así que los datos no pueden decirnos qué pasaría con una receta nueva.
>
> Lo que sí podemos medir es esto: entre rollos del mismo producto, ¿lo que trae el rollo del MC4 (su corona, temperaturas, espesor) ayuda a anticipar cuánto tiene que corregir el Skinpass y cuántos defectos salen?
>
> Si la respuesta es "mucho", tiene sentido ajustar la receta según cómo llega el rollo. Si es "poco", la oportunidad está en otro lado.
>
> Comparamos dentro del mismo producto porque el producto por sí solo explica el 84 % de las diferencias en fuerza. Si mezclamos productos, aparecen relaciones que en realidad son solo diferencias entre productos.

*Por qué la planteamos así:* Pasamos de una pregunta de "receta óptima", que los datos no pueden contestar, a una que sí pueden contestar y que sigue sirviendo para la misma decisión: ¿vale la pena adaptar la receta a la entrada? Así quedó escrita en la Propuesta de Validación Metodológica.

*De dónde sale:* Pregunta: Propuesta de Validación Metodológica, sección 1. 84 %: Notebook 01 (resultados/01_varianza_entre_dentro.csv). Relaciones falsas al mezclar productos (de −0.42 a −0.05): Notebook 02.

## 4 · Cómo lo medimos (1:00)
**Comparamos predicciones con y sin la información del MC4, y probamos en campañas y meses que el modelo no había visto**

- Modelo 1: solo el producto y la orden → Modelo 2: + datos del MC4 → Modelo 3: + datos del Skinpass
- Lo que mejora la predicción al agregar cada bloque es lo que ese bloque "explica"
- Probamos en campañas de rodillo distintas a las de entrenamiento (581 campañas)
- Guardamos noviembre y diciembre sin tocar, como examen final

**Guion (lo que decimos):**

> El método es sencillo de explicar. Armamos un modelo que solo conoce el producto y la orden. Luego le agregamos todo lo que sabemos del rollo en el MC4. Después, lo que sabemos del Skinpass: rodillo, operador, campaña.
>
> Si al agregar el MC4 la predicción mejora mucho, el MC4 importa. Si casi no mejora, importa poco.
>
> Para no engañarnos, siempre medimos con campañas de rodillo que el modelo no había visto, y dejamos noviembre y diciembre guardados como un examen final que solo abrimos al terminar.

*Por qué la planteamos así:* Esta lámina no estaba en el borrador anterior. La agregamos porque sin ella el público no sabe qué significa "explica poco". Evitamos términos como R² y usamos "cuánto mejora la predicción".

*De dónde sale:* Modelos anidados M1 a M4: Notebook 04. Prueba por campaña: Notebook 04, sección 3.1. Noviembre y diciembre reservados: Notebook 03 (particiones) y Notebook 08.

## 5 · Hallazgo 1 (2:00)
**Saber cómo llegó el rollo del MC4 casi no ayuda a anticipar cuánto corrige el Skinpass**

*Figura:* `figuras/04_validacion_campana.png`

**Guion (lo que decimos):**

> Este es el resultado central. Piensen en todas las diferencias de bending entre rollos del mismo producto como 100 partes.
>
> Con la información del MC4, el modelo anticipa menos de 1.5 de esas 100 partes. Con la información del propio Skinpass, unas 12. [Señalar en la gráfica: la barra del MC4 está casi en cero.]
>
> Con los defectos pasa lo mismo: agregar el MC4 no mejora la predicción de las retenciones por defecto físico.
>
> Y el examen final de noviembre y diciembre lo confirma: ahí el MC4 tampoco ayudó.
>
> Importante: decimos que el MC4 no ayuda a anticipar. No decimos que el MC4 nunca importe.

*Por qué la planteamos así:* Es la respuesta directa a la pregunta, por eso va antes de la mitad de la presentación. Traducimos "puntos de R²" a "partes de 100" para que se entienda sin estadística.

*De dónde sale:* Notebook 04, sección 3.1 (resultados/04_validacion_por_campana.csv): MC4 +1.3, Skinpass +11.8 en campañas no vistas. Defectos: Notebook 05 (resultados/05_gbdt_anidados.csv). Examen final: Notebook 08, H2 (−1.2).

## 6 · Hallazgo 2 (1:30)
**Lo que sí se nota: el inicio de cada campaña de rodillo y el tiempo que el rollo espera**

- **−78 kN** menos fuerza en las primeras 10 piezas de una campaña de rodillo
- **≈130 kN** que baja el bending a lo largo de la campaña
- **+49 kN** más fuerza de lo previsto por cada ~4 días que el rollo espera entre el MC4 y el Skinpass

**Guion (lo que decimos):**

> Si no es el MC4, ¿qué mueve el esfuerzo del Skinpass? Encontramos dos cosas.
>
> La primera es el rodillo. En las primeras 10 piezas de cada campaña, la fuerza es unos 78 kN más baja: el rodillo nuevo todavía se está asentando. Y a lo largo de la campaña el bending baja unos 130 kN. El preset no anticipa ese arranque, y ajustarlo es fácil.
>
> La segunda es el tiempo de espera. Entre más días pasa el rollo entre el MC4 y el Skinpass, más fuerza necesita de la que el preset preveía: unos 49 kN más por cada 4 días, aproximadamente.
>
> Curiosamente, esa espera es la única "herencia" del MC4 que encontramos con un efecto claro.

*Por qué la planteamos así:* Responde la pregunta obvia del público: "si no es el MC4, ¿entonces qué?". El efecto del rodillo lo medimos comparando piezas dentro de la misma campaña. Así no se confunde con el producto ni con el operador.

*De dónde sale:* Rodillo: Notebook 07 (resultados/07_posicion_campana.csv): fuerza real −78 kN en las primeras 10 piezas (rango −105 a −51); bending de +86 a −45 kN. Espera: Notebook 06 (resultados/06_dml.csv): +49 kN por desviación estándar (rango 40 a 59). La desviación estándar de la espera dentro del mismo producto es de 3.8 días.

## 7 · Hallazgo 3: la oportunidad (1:30)
**La mayor oportunidad no es del acero: la mitad de los rollos que exceden el peso de su orden y no se dividen se retienen**

*Figura:* `figuras/08_intervencion_A.png`

**Guion (lo que decimos):**

> Ahora, la oportunidad más grande que encontramos.
>
> Cuando un rollo pesa más de lo que pide su orden y no se divide, se retiene casi la mitad de las veces: 49 % de enero a octubre, y 61 % en el examen de noviembre y diciembre. Si se divide, la retención baja a 0.3 %. [Señalar el panel izquierdo.]
>
> Si se hubiera revisado en la planeación que cada rollo cabe en el peso de su orden, se habrían podido evitar hasta unas 790 retenciones y 19,700 toneladas en diez meses. Es un máximo: supone que todos esos rollos se podían dividir o reasignar.
>
> También hay un costo: por cada 100 rollos que se dividen aparecen unas 3 retenciones por peso bajo. A cambio se evitan unas 48 por peso alto.

*Por qué la planteamos así:* Viene de separar las retenciones por peso de las de defecto (lámina 2). Sin esa separación, esta oportunidad habría quedado escondida dentro de "calidad". Mostramos el costo para no vender solo la parte buena.

*De dónde sale:* Notebook 05, sección 5 (oportunidad: ~790 retenciones, ~19,700 t). Notebook 08, H1 (resultados/08_evaluacion_prueba.csv: 60.8 % contra 0.10 %) y sección 4 (balance: −48 / +3 por cada 100).

## 8 · Por qué creerlo (1:30)
**Encontramos tres trampas que inflaban los resultados; si no las corregíamos, la conclusión habría sido la contraria**

- Una etiqueta de defecto se calculaba con las mismas mediciones que queríamos probar: era obvio que "las predecía"
- La desviación se calcula restando el preset: el preset la "explicaba" por pura resta (73 % del bending)
- El diámetro del rodillo delataba la campaña: el modelo memorizaba campañas; en campañas nuevas, el aporte del Skinpass bajó de 24 a 12 de cada 100

**Guion (lo que decimos):**

> ¿Por qué creernos? Porque buscamos activamente en qué nos podíamos estar engañando, y encontramos tres trampas.
>
> Una: una de las etiquetas de defecto era una regla automática calculada con las mismas mediciones del MC4. Claro que el MC4 la "predecía": era la misma información. La quitamos.
>
> Dos: la desviación es lo real menos lo programado. Si le das al modelo lo programado, "explica" la desviación por pura resta. Lo separamos.
>
> Tres: el diámetro del rodillo identificaba cada campaña, así que el modelo memorizaba en vez de aprender. Por eso medimos siempre en campañas nuevas.
>
> Si no hubiéramos corregido esto, habríamos concluido que el MC4 explica las retenciones. Es justo lo contrario de lo que pasa.

*Por qué la planteamos así:* La guía pide explicar por qué creer el resultado. La mejor razón es mostrar los errores que encontramos y corregimos. Cada trampa se explica con un ejemplo sencillo, sin términos técnicos.

*De dónde sale:* Etiqueta de defecto (B1): Notebook 05. Desviación contra preset (73 %): Notebook 04, sección 1.1. Diámetro y campaña (24 → 12): Notebook 04, sección 3.1 (resultados/04_validacion_por_campana.csv).

## 9 · Por qué creerlo (1:00)
**Intentamos romper el resultado con cuatro métodos distintos y un examen final, y se sostuvo**

*Figura:* `figuras/09_robustez.png`

**Guion (lo que decimos):**

> También intentamos romper nuestro propio resultado. Usamos cuatro tipos de modelo distintos, desde uno muy simple hasta uno muy flexible. En todos, el MC4 aporta como máximo 1.5 de cada 100 partes.
>
> En el examen de noviembre y diciembre, cuatro de cinco hallazgos se sostuvieron. Uno no: ahí los datos del Skinpass, como el operador, tampoco mejoraron la predicción del bending. Lo decimos tal cual.
>
> Y hay una excepción que vale la pena revisar: en dos productos del grado C071TM, el MC4 sí ayuda a anticipar la fuerza. Pero son solo dos productos, así que es una pista, no una conclusión.

*Por qué la planteamos así:* Contar lo que no se sostuvo y la excepción da más credibilidad que mostrar solo lo que salió bien. Los criterios del examen final se escribieron antes de abrirlo.

*De dónde sale:* Cuatro métodos: Notebook 09 (resultados/09_ajuste_hiperparametros.csv, 09_otros_algoritmos.csv, 09_residuo.csv). Excepción C071TM (+17 puntos en fuerza): resultados/09_por_producto.csv. Examen final: Notebook 08 (resultados/08_evaluacion_prueba.csv).

## 10 · Qué implica y qué no (1:30)
**Ajustar la receta según el MC4 tiene poco que ganar; si la fuerza causa defectos de forma, todavía no se puede saber**

- Sí implica: corregir el preset con datos del MC4 tiene poco margen de mejora
- No implica que el MC4 nunca importe: el tiempo de espera sí se nota
- No sabemos si bajar la fuerza reduciría los defectos de forma: van juntos (en modo Fuerza hay ~4 veces más probabilidad), pero no sabemos qué causa qué
- Falta un dato clave: no hay medición de planeza a la salida

**Guion (lo que decimos):**

> ¿Qué significa todo esto para la planta?
>
> Significa que ajustar la receta del Skinpass según los datos del MC4 tiene poco que ganar. Eso responde a la pregunta original.
>
> No significa que el MC4 no importe nunca: el tiempo de espera sí se nota.
>
> Y hay algo que no podemos afirmar. Las piezas con más fuerza, o las que corren en modo Fuerza, tienen más defectos de forma. Pero no sabemos si la fuerza causa el defecto o si al rollo que ya venía mal se le aplica más fuerza. Las pruebas de control que hicimos no pasaron, y eso indica que falta información. Para saberlo haría falta medir la planeza a la salida, y hoy no se registra.

*Por qué la planteamos así:* Separar con claridad lo que se puede afirmar de lo que no evita que se tome una decisión con base en una relación que puede no ser causal.

*De dónde sale:* Modo Fuerza (razón de momios 3.85): Notebook 05 (resultados/05_logistica_forma.csv). Fuerza → forma, sin efecto una vez controlado, y pruebas de control fallidas: Notebook 06 (resultados/06_dml.csv). Sin planeza: Propuesta metodológica, ajuste 4, y Notebook 00.

## 11 · Qué proponemos probar (2:00)
**Proponemos una prueba de 4 semanas: revisar en la planeación que cada rollo cabe en el peso de su orden**

- Cada semana, a la mitad de los rollos que exceden su orden (al azar, rollo por rollo) se les aplica la regla; la otra mitad sigue igual
- Con 4 semanas, si la regla reduce las retenciones a la mitad, lo detectamos 84 de cada 100 veces
- Vigilamos que no suban las retenciones por peso bajo ni los días de espera; si suben, se detiene la prueba
- Segundo cambio, más simple: ajustar el preset al inicio de cada campaña de rodillo y observarlo 12 semanas

**Guion (lo que decimos):**

> Lo que proponemos validar es la regla de peso. Funciona así: cada semana, de los rollos que exceden el peso de su orden, se elige al azar la mitad. A esos se les revisa en la planeación que quepan en su orden, dividiéndolos o reasignándolos. La otra mitad sigue como hoy.
>
> Así, al final se comparan dos grupos iguales salvo por la regla. Es la forma más limpia de saber si funciona.
>
> ¿Por qué al azar rollo por rollo y no por familia de producto? Porque una sola familia concentra el 31 % de los casos. Si sorteamos por familias, con pocas familias no podríamos ver nada: detectaríamos el efecto solo 11 de cada 100 veces. Rollo por rollo lo detectamos 84 de cada 100 en cuatro semanas.
>
> Y para no causar otro problema, vigilamos las retenciones por peso bajo y los días de espera. Si suben, se detiene la prueba.

*Por qué la planteamos así:* Proponemos probar el hallazgo con más impacto y más fácil de aplicar. La duración no la elegimos a ojo: simulamos la prueba sobre semanas reales de 2025.

*De dónde sale:* Diseño y potencia: Notebook 08, secciones 4 a 6 (resultados/08_potencia_A_por_rollo.csv: 0.84 en 4 semanas; resultados/08_potencia_A.csv: 0.11 por familia). Cambio en el preset al inicio de la campaña: Notebook 08 (resultados/08_potencia_D_monitoreo.csv).

## 12 · Cierre (1:00)
**Lo que sabemos, lo que no sabemos y lo que lo resolvería**

- Sabemos: cómo llega el rollo del MC4 explica menos de 1.5 de cada 100 partes del bending; la espera entre líneas y el arranque del rodillo sí se notan
- No sabemos: si la fuerza o el modo Fuerza causan los defectos de forma
- Lo resolvería: la prueba de peso de 4 semanas, y empezar a registrar la planeza de salida, por qué se elige el modo Fuerza y los ajustes del operador

**Guion (lo que decimos):**

> Para cerrar, tres frases.
>
> Lo que sabemos: cómo llega el rollo del Molino Caliente explica muy poco de lo que corrige el Skinpass. Lo que sí se nota es el tiempo de espera y el arranque de cada campaña de rodillo.
>
> Lo que no sabemos: si la fuerza alta causa los defectos de forma.
>
> Lo que lo resolvería: una prueba de cuatro semanas con la regla de peso, que podría evitar cientos de retenciones, y empezar a registrar tres datos: la planeza de salida, por qué se elige el modo Fuerza y qué ajustes hace el operador.
>
> Gracias. Con gusto respondemos sus preguntas.

*Por qué la planteamos así:* La guía pide terminar con tres frases: qué es verdad, qué no se sabe y qué lo resolvería. Terminamos en "proponemos validar", sin prometer resultados que todavía no se han probado.

*De dónde sale:* Guía de la presentación ("las tres frases"). Síntesis de los notebooks 04 a 09. Datos que faltan: Notebook 08, sección 6.

## R1 · Respaldo (si preguntan)
**¿Por qué comparar dentro del mismo producto? El preset de fuerza se equivoca distinto en cada producto: de −32 % a +14 %**

*Figura:* `figuras/02_sesgo_producto.png`

**Guion (lo que decimos):**

> Si nos preguntan por qué insistimos en comparar dentro del mismo producto: aquí se ve que el preset de fuerza tiene un error propio en cada producto. En unos se queda corto hasta 32 %, en otros se pasa 14 %. Y está ligado al espesor.
>
> Si mezcláramos productos, ese error parecería un efecto del MC4.

*Por qué la planteamos así:* Justifica la decisión de la lámina 3 con datos.

*De dónde sale:* Notebook 02, sección 8 (resultados/02_sesgo_preset_fuerza_por_producto.csv).

## R2 · Respaldo (si preguntan)
**Sí había variación del MC4 que pudiera explicar algo: la corona cambia mucho entre rollos del mismo producto**

*Figura:* `figuras/01_varianza_grupos.png`

**Guion (lo que decimos):**

> Si nos preguntan "¿y si el MC4 no explica nada porque no varía?": no es el caso. Por ejemplo, el 91 % de la variación de la corona ocurre entre rollos del mismo producto. Había variación del MC4, simplemente no se refleja en el Skinpass.

*Por qué la planteamos así:* Descarta una explicación alternativa del hallazgo 1.

*De dónde sale:* Notebook 01, sección 6 (resultados/01_varianza_entre_dentro.csv).

## R3 · Respaldo (si preguntan)
**Cómo cambian la fuerza y el bending a lo largo de una campaña de rodillo**

*Figura:* `figuras/07_posicion_esfuerzo.png`

**Guion (lo que decimos):**

> Si nos preguntan por el rodillo: comparamos cada pieza contra las de su misma campaña, mismo producto y ancho, y mismo operador. El asentamiento se ve en las primeras ~20 piezas.
>
> El diámetro del rodillo, que cambia con cada rectificado, no mostró efecto.

*Por qué la planteamos así:* Detalle del hallazgo 2.

*De dónde sale:* Notebook 07 (resultados/07_posicion_campana.csv, 07_vida_rodillo.csv, 07_placebo.csv).

## R4 · Respaldo (si preguntan)
**El examen final de noviembre y diciembre: criterios escritos antes de abrirlo**

- Peso: 60.8 % retenidos sin dividir contra 0.10 % divididos · se sostiene
- El MC4 no mejora la predicción del bending · se sostiene
- Los datos del Skinpass sí la mejoran · no se sostiene (−6.1)
- Arranque del rodillo: −156 kN · se sostiene
- Espera → más fuerza: +66 kN · se sostiene

**Guion (lo que decimos):**

> Aquí está el examen completo. Una aclaración honesta: la tasa de retención por peso de noviembre y diciembre la consultamos al diseñar la prueba, así que ese punto no fue totalmente "a ciegas". Los otros cuatro sí.

*Por qué la planteamos así:* Transparencia sobre el examen final.

*De dónde sale:* Notebook 08, sección 2 (resultados/08_evaluacion_prueba.csv).

## R5 · Respaldo (si preguntan)
**¿Por qué no decimos que la fuerza causa defectos? Al controlar lo demás, el efecto desaparece y las pruebas de control fallan**

*Figura:* `figuras/06_dml.png`

**Guion (lo que decimos):**

> La comparación simple dice que más fuerza va con más defectos de forma. Cuando controlamos por todo lo demás, el efecto se va a cero.
>
> Además, hicimos pruebas de control: le preguntamos al método por relaciones que no deberían existir. Encontró algunas, y eso significa que falta información.

*Por qué la planteamos así:* Respalda la lámina 10.

*De dónde sale:* Notebook 06 (resultados/06_dml.csv).
