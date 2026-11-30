# Presentación final (15 minutos): versión para presentar

Versión visual: subpágina «Presentación» del artifact. Lenguaje sencillo; cada lámina trae guion, por qué se planteó así y de dónde sale cada dato.

## Palabras que vamos a usar

- **MC4 (Molino Caliente 4):** La línea donde se lamina el rollo en caliente. Es lo que el rollo "trae" al llegar al Skinpass: corona, espesor, temperaturas.
- **Skinpass:** La línea que le da al rollo un último paso en frío para dejarlo plano y con la elongación pedida.
- **Receta:** La configuración con la que el Skinpass procesa cada producto: la elongación objetivo y los valores programados de fuerza, bending y tensiones. La pregunta de Ternium es si conviene ajustarla según cómo llega cada rollo del MC4.
- **Preset:** Los valores de la receta que el sistema programa antes de que pase cada pieza (fuerza, bending, tensiones). Lo real se compara contra el preset.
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
> Les adelantamos la respuesta: con los datos de 2025, **la forma en que llega el rollo del Molino Caliente explica muy poco de lo que pasa en el Skinpass**. Donde sí encontramos una oportunidad clara es **en el peso de los rollos y en el inicio de cada campaña de rodillo**.
>
> En los próximos 15 minutos les mostramos por qué lo creemos, qué no podemos afirmar todavía y qué proponemos probar.

*Por qué la planteamos así:* Abrimos con la pregunta tal como la entiende la planta y damos la respuesta desde el primer minuto. La guía del curso pide que el público sepa a dónde vamos antes de ver los detalles.

*De dónde sale:* Pregunta: reto planteado por Ternium (entrega 1) y Propuesta de Validación Metodológica. Respuesta: síntesis de los notebooks 04 a 09.

**Preguntas que podrían hacer:**

- **¿Qué es exactamente "la receta" del Skinpass?** Es el preset: la fuerza, el bending y las tensiones que el sistema programa para cada producto antes de que pase la pieza. Lo que Ternium quería saber es si conviene cambiar ese preset según cómo llega cada rollo.
- **¿Por qué solo 2025?** Son los datos que Ternium nos compartió: los registros del MC4 y del Skinpass de enero a diciembre de 2025. Un año completo alcanza para ver campañas de rodillo, cambios de producto y temporadas.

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
> Cuando revisamos por qué se retenían, nos llevamos una sorpresa: **el 41 % de lo retenido no fue por un defecto del acero**, sino porque el rollo pesaba más o menos de lo que pedía la orden. Por eso, desde el principio, separamos esas retenciones administrativas de los defectos físicos.
>
> El tercer número, 57,099, es nuestra base de trabajo. Para saber si lo que pasa en el Skinpass viene del Molino Caliente, primero hay que saber de qué rollo salió cada pieza. Unimos cada pieza del Skinpass con su rollo del MC4 usando el número de material, que es el mismo en las dos líneas. De las 58,786 piezas que pasaron por el Skinpass en 2025, **logramos unir 57,099, el 97 %**.
>
> Ese 97 % importa: significa que casi no perdimos información al unir las dos líneas. Todo lo que les vamos a mostrar sale de esas 57,099 piezas.

*Por qué la planteamos así:* El problema no lo inventamos: es la pregunta que Ternium planteó al inicio del reto. Las cifras de retención vienen de la Propuesta de Validación Metodológica, y las comprobamos una por una contra los datos (todas coinciden). Mostramos el 41 % porque cambia la forma de ver el problema: no todo lo retenido es un problema de calidad.

*De dónde sale:* Pregunta: reto de Ternium (docs/entregas/entrega1). 4,415 piezas, 82,510 t y 1,846 piezas por peso: Propuesta metodológica, comprobadas en el Notebook 00 (resultados/00_cifras_propuesta.csv). 57,099 de 58,786 piezas unidas por el número de material (Material Salida MC4 = Material Entrada SKP): Notebook 00.

**Preguntas que podrían hacer:**

- **¿Qué pasó con el otro 3 %? ¿Por qué no lo pudieron unir?** Son 1,687 piezas y las revisamos por grupos. 1,059 (el 63 %) pasaron por el Skinpass en los primeros días de enero (la mitad, en los primeros 2 días). Vienen de rollos que se laminaron en el MC4 en diciembre de 2024, y nuestros datos del MC4 empiezan el 31 de diciembre de 2024: su rollo existe, pero no está en la base. 75 tienen un número de material con otra numeración (empieza con 2B o 3B en lugar de 4A); lo más probable es que vengan de otra línea y nunca pasaron por el MC4 de Pesquería. Las 553 restantes son en su mayoría reprocesos (63 %), piezas que vuelven a entrar al Skinpass y probablemente traen un número nuevo, que ya no es el del rollo original del MC4. Esto último es nuestra lectura de los datos; habría que confirmarlo con Ternium.
- **¿Ese 3 % cambia los resultados?** Muy poco, pero lo reportamos. En esas piezas hay más retenciones (20 % contra 7.5 % en general) porque muchas son reprocesos. En total contienen 343 de las 4,415 retenciones (7.8 %). Como comparamos dentro del mismo producto y la mayoría son de enero o reprocesos, no esperamos que cambie la conclusión sobre el MC4.
- **¿Por qué separar las retenciones por peso de las de defecto?** Porque no son un problema del acero. Según la Propuesta metodológica, entre el 70 y el 80 % de los rollos retenidos por peso sí cumplían su tolerancia en el MC4. Si las mezclamos con los defectos, parecería que el MC4 causa defectos cuando en realidad es un tema de planeación.
- **Si el MC4 hace casi 150 mil rollos, ¿por qué solo 58 mil piezas en el Skinpass?** Porque no todos los rollos del MC4 van al Skinpass; muchos van a otros destinos. Y un rollo puede dar más de una pieza en el Skinpass: las 57,099 piezas unidas vienen de 48,143 rollos.

## 3 · La pregunta que sí podemos responder (1:30)
**No podemos probar recetas nuevas, pero sí medir si lo que trae el rollo del MC4 ayuda a anticipar el Skinpass**

*Figura:* `figuras/01_producto_vs_dentro.png`

**Guion (lo que decimos):**

> **Lo que pasa:** Ternium quería saber cuál es la mejor receta para cada rollo. Con datos históricos eso no se puede probar, porque cada producto siempre corrió con su receta. Lo que sí podemos medir es **si lo que trae el rollo del MC4 ayuda a anticipar cuánto corrige el Skinpass**. Y para que la comparación sea justa, siempre comparamos rollos del mismo producto.
>
> **Cómo leer la gráfica:** cada barra es una variable. Piensen en todas las diferencias que hay entre las piezas en esa variable. La parte gris es la que se explica solo con saber de qué producto es la pieza. La parte azul es lo que cambia entre rollos del mismo producto, aunque en papel sean iguales. Los dos recuadros naranjas son los datos que nos importan.
>
> [Desviación de la fuerza.] **84 de 100 es gris: casi toda la diferencia en la fuerza viene de qué producto es.** Por eso comparamos siempre dentro del mismo producto; si no, el producto se lo llevaría todo.
>
> [Corona.] **La corona es casi toda azul (91): el MC4 sí entrega rollos distintos aunque sean del mismo producto.**
>
> [Desviación del bending.] Y lo que corrige el Skinpass en el bending también cambia de rollo a rollo (93). Entonces la pregunta es: ¿los rollos que llegan con más corona son los que más se corrigen? Eso lo respondemos en la lámina 5.

*Por qué la planteamos así:* Pasamos de una pregunta de "receta óptima", que los datos no pueden contestar, a una que sí pueden contestar y que sirve para la misma decisión. La gráfica justifica dos cosas: comparar dentro del mismo producto (84) y que el MC4 tiene variación que podría explicar algo (91).

*De dónde sale:* Pregunta: Propuesta de Validación Metodológica, sección 1. Figura: Notebook 01, celda «Figura para presentar» (figuras/01_producto_vs_dentro.png), a partir de resultados/01_varianza_entre_dentro.csv.

**Preguntas que podrían hacer:**

- **¿Por qué no usaron la velocidad, la rugosidad del rodillo o la planeza?** Porque no existen en la base. Las columnas de forma final, código de forma, reflectividad e intensidad tienen 0 registros, y no hay velocidad ni rugosidad. Es una de las limitaciones principales y por eso, al final, recomendamos empezar a registrarlas.
- **¿Qué cuenta como "mismo producto"?** Misma norma, mismo grado de salida, misma familia (PRAM) y mismo rango de espesor. Es la combinación que define cómo se programa el Skinpass.
- **¿Por qué el análisis de esfuerzo es solo en modo Elongación?** Porque en modo Fuerza el preset de fuerza viene en 0: no hay un valor programado contra el cual medir la desviación. Esas piezas sí entran en el análisis de defectos.

## 4 · Cómo lo medimos (1:00)
**Comparamos tres modelos: lo que mejora el 2 o el 3 frente al 1 es lo que aporta esa información**

      1**Base: producto y orden**espesor, ancho, peso
      vs
      2**Base + datos del MC4**corona, acuñamiento, errores de espesor y ancho, temperaturas, espera
      vs
      3**Base + datos del Skinpass**rodillo, campaña, operador
    Si el modelo 2 casi no mejora frente al 1, **el MC4 aporta poco**.
    Algoritmo: LightGBM · Entrenamiento y validación: enero–octubre · Prueba: noviembre–diciembre

**Guion (lo que decimos):**

> Para medirlo usamos **LightGBM, un algoritmo de machine learning**, y armamos tres modelos que intentan anticipar cuánto corrige el Skinpass.
>
> [Caja 1.] El modelo base solo conoce el producto y la orden: espesor, ancho y peso. [Caja 2.] El segundo es la base más todo lo que sabemos del rollo en el MC4. [Caja 3.] El tercero es la base más lo del Skinpass: rodillo, campaña y operador.
>
> Comparamos el 2 y el 3 contra la base. **Si el modelo con el MC4 casi no mejora, el MC4 aporta poco.**
>
> Entrenamos y validamos con los datos de enero a octubre, y probamos con noviembre y diciembre, que el modelo nunca vio.

*Por qué la planteamos así:* Una sola idea visual: tres capas de información y la regla para leer el resultado. El detalle de cómo se dividieron los datos queda en las preguntas, por si lo piden.

*De dónde sale:* Modelos anidados M1 (producto y orden), M2 (+ MC4) y M3 (+ Skinpass): Notebook 04. Validación con campañas no vistas (5 grupos de campañas): Notebook 04, sección 3.1.

**Preguntas que podrían hacer:**

- **¿No se mezclan rollos de la misma colada entre entrenamiento y prueba?** Sí pasaba: una colada se reparte en varios programas, y 865 coladas tenían piezas en los dos periodos. Lo comprobamos repitiendo la prueba de noviembre y diciembre sin esas piezas: el MC4 sigue sin mejorar la predicción del bending (−2.2 puntos). La fuga por colada no estaba escondiendo nada.
- **¿Cómo dividieron los datos para entrenar y validar?** Usamos las 51,899 piezas en modo Elongación. Con las de enero a octubre (43,175 piezas, 581 campañas de rodillo) entrenamos y validamos: repartimos las campañas en 5 grupos, el modelo aprende con 4 y lo calificamos con el quinto, que nunca vio, y repetimos 5 veces. Noviembre y diciembre (8,724 piezas) los dejamos aparte y los usamos una sola vez al final, para comprobar los resultados.
- **¿Qué tipo de modelo usaron?** El principal es LightGBM, un método que combina muchos árboles de decisión; es de los más usados para datos de planta porque capta relaciones no lineales. Para no depender de él, repetimos todo con modelos más simples (regresión) y con otro tipo de árboles (lámina 9).
- **¿Por qué no entrenar con todo el año?** Porque entonces no tendríamos un examen honesto. Si el modelo ya vio noviembre y diciembre, no podemos saber si funciona con datos nuevos.
- **¿Por qué calificar con campañas que el modelo no vio, y no con piezas al azar?** Porque las piezas de una misma campaña se parecen mucho. Si mezclamos piezas al azar, el modelo reconoce la campaña y parece que acierta, pero solo está memorizando. Es la trampa 3 de la lámina 8.

## 5 · Hallazgo 1 (2:00)
**Saber cómo llegó el rollo del MC4 casi no ayuda a anticipar cuánto corrige el Skinpass**

*Figura:* `figuras/04_aporte_por_bloque.png`

**Guion (lo que decimos):**

> **Con el algoritmo obtuvimos esto:** **al darle los datos del MC4, la predicción del bending mejora solo 1.3 puntos de cada 100; con los datos del Skinpass mejora 13, unas 10 veces más.**
>
> **Cómo leer la gráfica:** cada barra es cuánto mejora la predicción frente al modelo base. Naranja, con datos del MC4; azul, con datos del Skinpass. Izquierda, bending; derecha, fuerza.
>
> [Panel izquierdo.] **La barra naranja apenas se ve: +1.3.** La azul llega a +13.
>
> [Panel derecho.] En la fuerza, el MC4 agrega solo +0.6. El Skinpass queda en −2.4: con campañas nuevas no ayuda.
>
> **No decimos que el MC4 no importe; decimos que, con lo que se mide hoy, no ayuda a anticipar.**

*Por qué la planteamos así:* Es la respuesta directa a la pregunta, por eso va antes de la mitad de la presentación. Traducimos "puntos de R²" a "partes de 100" para que se entienda sin estadística. La gráfica se rehízo para presentar: muestra solo cuánto agrega cada bloque, con el número del MC4 destacado en naranja.

*De dónde sale:* Figura: Notebook 04, sección 3.1, celda «Figura para presentar» (figuras/04_aporte_por_bloque.png), hecha a partir de resultados/04_validacion_por_campana.csv. Bending: MC4 +1.3 y Skinpass +13.0 sobre la base. Fuerza: base 27, MC4 +0.6 y Skinpass −2.4. Defectos: Notebook 05 (resultados/05_gbdt_anidados.csv). Examen final: Notebook 08, H2 (−1.2).

**Preguntas que podrían hacer:**

- **¿Entonces la corona y las temperaturas del MC4 no importan?** No decimos eso. Decimos que la variación que hubo en 2025, dentro de un mismo producto, no ayuda a anticipar cuánto corrige el Skinpass. Puede ser que esas diferencias sean demasiado pequeñas para notarse, o que el control del Skinpass ya las compense. Con estos datos no podemos distinguir entre las dos.
- **Si el Skinpass anticipa 12 de 100, ¿qué pasa con las otras 88?** No se pueden anticipar con los datos que hay. Faltan cosas que probablemente explican mucho: la planeza real de la lámina, los ajustes que hace el operador y la velocidad. Por eso recomendamos registrarlas.
- **Si la espera entre líneas da +49 kN, ¿por qué el MC4 solo agrega 0.6 puntos en la fuerza?** Porque las dos cosas son ciertas a la vez. El efecto de la espera es real, pero pequeño comparado con lo mucho que varía la desviación de fuerza: entre rollos del mismo producto, la desviación típica es de unos 490 kN, y 49 kN es una décima parte de eso. Un efecto real puede ser demasiado pequeño para mejorar mucho una predicción.
- **¿Por qué la base del bending anticipa cero?** Porque el bending casi no depende del producto: el 93 % de sus diferencias ocurre entre rollos del mismo producto. Saber el producto, el espesor y el ancho no ayuda a anticiparlo.
- **¿Y en la fuerza, de verdad el MC4 no aporta nada?** En enero a octubre aporta menos de 1 punto. En noviembre y diciembre aportó unos 6 puntos, con o sin coladas compartidas. Es compatible con el efecto de los días de espera, que en esos meses fue mayor. Por eso decimos que la conclusión es firme para el bending y que en la fuerza hay un aporte modesto que conviene seguir.
- **¿Y para los defectos, cuánto mejora el MC4?** Nada. Por ejemplo, en la etiqueta automática de defectos el modelo sin MC4 detecta 9.7 veces mejor que el azar; al agregar el MC4 queda en 9.3. En las retenciones que registra el inspector tampoco mejora.

## 6 · Hallazgo 2 (1:30)
**Lo que sí se nota: el inicio de cada campaña de rodillo y el tiempo que el rollo espera**

- **−78 kN** menos fuerza en las primeras 10 piezas de una campaña de rodillo
- **≈130 kN** que baja el bending a lo largo de la campaña
- **+49 kN** más fuerza de lo previsto por cada ~4 días que el rollo espera entre el MC4 y el Skinpass

**Guion (lo que decimos):**

> Si no es el MC4, ¿qué mueve el esfuerzo del Skinpass? Encontramos dos cosas.
>
> La primera es el rodillo. [Primer número.] En las primeras 10 piezas de cada campaña, **la fuerza real es unos 78 kN más baja** que en las piezas 21 a 40 de esa misma campaña: el rodillo nuevo todavía se está asentando. El preset no anticipa ese arranque, y ajustarlo es fácil.
>
> [Segundo número.] El bending, en cambio, empieza alto y va bajando. Entre el arranque y la pieza 80, más o menos, baja unos 130 kN. Esa baja sí viene del preset: el bending programado también baja, así que parece una práctica de operación.
>
> [Tercer número.] La segunda es el tiempo de espera. Un rollo espera en promedio entre 5 y 7 días entre el MC4 y el Skinpass. Entre más días espera, más fuerza necesita de la que el preset preveía: **unos 49 kN más por cada 4 días, aproximadamente**.
>
> Curiosamente, esa espera es la única "herencia" del MC4 que encontramos con un efecto claro.

*Por qué la planteamos así:* Responde la pregunta obvia del público: "si no es el MC4, ¿entonces qué?". El efecto del rodillo lo medimos comparando piezas dentro de la misma campaña. Así no se confunde con el producto ni con el operador.

*De dónde sale:* Rodillo: Notebook 07 (resultados/07_posicion_campana.csv): fuerza real −78 kN en las primeras 10 piezas (rango −105 a −51); bending de +86 a −45 kN. Espera: Notebook 06 (resultados/06_dml.csv): +49 kN por desviación estándar (rango 40 a 59). La desviación estándar de la espera dentro del mismo producto es de 3.8 días.

**Preguntas que podrían hacer:**

- **¿Por qué un rollo que espera más necesita más fuerza?** No lo sabemos con certeza. Una explicación posible es que el acero cambia sus propiedades con el tiempo después de laminado, lo que en metalurgia se conoce como envejecimiento. Lo dejamos como pregunta para el equipo de metalurgia de Ternium; los datos solo muestran que pasa.
- **¿Cómo saben que es el rodillo y no otra cosa?** Comparamos piezas dentro de la misma campaña, del mismo producto y ancho y con el mismo operador. Además hicimos una prueba de control: revisamos si las características del rollo del MC4 (corona, temperaturas) también cambian según la posición en la campaña. No cambian, así que la diferencia no viene de que lleguen rollos distintos al inicio.
- **¿El arranque del rodillo afecta los defectos?** Hay una señal. Entre las piezas 61 y 80 de la campaña, la probabilidad de un defecto de forma sube unos 0.24 puntos porcentuales (margen de 0.06 a 0.41). Como el riesgo base es de 0.24 %, es aproximadamente el doble. Pero los defectos de forma son pocos (101 casos), así que lo tratamos como una pista y no como hallazgo principal. Además, no parece venir de que se aplique menos bending.
- **¿Influye el diámetro del rodillo?** No. El diámetro cambia con cada rectificado y no mostró efecto en la fuerza ni en el bending.

## 7 · Hallazgo 3: la oportunidad (1:30)
**La mayor oportunidad no es del acero: la mitad de los rollos que exceden el peso de su orden y no se dividen se retienen**

*Figura:* `figuras/08_peso_dividir.png`

**Guion (lo que decimos):**

> **Encontramos que** **cuando un rollo excede el peso de su orden y no se divide, se retiene casi la mitad de las veces.**
>
> **Cómo leer la gráfica:** son los rollos que pesan más de lo que pide su orden. Arriba, los que no se dividen; abajo, los que sí. La barra es el porcentaje que se retuvo por exceso de peso, de enero a octubre.
>
> [Barra roja.] **Si no se divide, se retiene el 48.7 %: 798 de 1,638.** [Barra azul.] Si se divide, solo el 0.3 %: 46 de 14,000. En noviembre y diciembre se repitió: 60.8 % contra 0.3 %.
>
> [Recuadro.] Eso equivale a **hasta ~790 retenciones y ~19,700 t evitables en diez meses**. Es un máximo, porque supone que todos esos rollos se podían dividir o reasignar.

*Por qué la planteamos así:* Viene de separar las retenciones por peso de las de defecto (lámina 2). Sin esa separación, esta oportunidad habría quedado escondida dentro de "calidad". Mostramos el costo para no vender solo la parte buena.

*De dónde sale:* Figura: Notebook 08, celda «Figura para presentar» (figuras/08_peso_dividir.png). Enero-octubre: 798 de 1,638 retenidas sin dividir (48.7 %) contra 46 de 14,000 divididas (0.3 %); noviembre-diciembre: 257 de 423 (60.8 %) contra 9 de 2,610 (0.3 %). Notebook 05, sección 5 (oportunidad: ~790 retenciones, ~19,700 t). Notebook 08, H1 (resultados/08_evaluacion_prueba.csv: 60.8 %; divididos 0.34 %, recalculado sobre base_analitica.parquet) y sección 4 (balance: −48 / +3 por cada 100).

**Preguntas que podrían hacer:**

- **¿Por qué no se dividen esos rollos?** No lo sabemos: el motivo no se registra. Es uno de los datos que pedimos empezar a guardar, porque sin él no sabemos cuántos de esos rollos realmente se podían dividir.
- **¿Las 790 retenciones son seguras?** No; es el máximo posible. Supone que todos los rollos que exceden su orden se podían dividir o reasignar. El número real será menor, y la prueba de la lámina 11 sirve justamente para medirlo.
- **¿Dividir no crea otro problema?** Sí, uno pequeño. Al dividir un rollo, a veces una de las dos piezas queda más ligera que el mínimo que pide la orden, y se retiene por peso bajo. Pero el saldo es muy favorable: por cada 100 rollos que se dividen se evitan unas 48 retenciones por exceso de peso y aparecen unas 3 por peso bajo. Por eso la prueba vigila también las retenciones por peso bajo.
- **¿Por qué en noviembre y diciembre fue peor, 61 %?** No lo investigamos a fondo. Lo importante es que el patrón se mantuvo en datos que no usamos para encontrarlo: los que no se dividen se retienen mucho y los que se dividen, casi nunca.

## 8 · Por qué creerlo (1:30)
**Encontramos tres trampas que inflaban los resultados; si no las corregíamos, la conclusión habría sido la contraria**

- **Una etiqueta de defecto se calculaba con las mismas mediciones** que queríamos probar: era obvio que "las predecía"
- **La desviación se calcula restando el preset:** el preset la "explicaba" por pura resta (73 % del bending)
- **El diámetro del rodillo delataba la campaña:** el modelo memorizaba campañas; en campañas nuevas, el aporte del Skinpass bajó de 24 a 12 de cada 100

**Guion (lo que decimos):**

> ¿Por qué creernos? Porque buscamos activamente en qué nos podíamos estar engañando, y encontramos tres trampas.
>
> Una: una de las etiquetas de defecto era una regla automática calculada con las mismas mediciones del MC4. Claro que el MC4 la "predecía": era la misma información. La quitamos.
>
> Dos: la desviación es lo real menos lo programado. Si le das al modelo lo programado, "explica" la desviación por pura resta: parecía que el Skinpass explicaba 73 de cada 100 partes del bending, y era aritmética. Lo separamos.
>
> Tres: el diámetro del rodillo identificaba cada campaña, así que el modelo memorizaba en vez de aprender. En la prueba fácil, el Skinpass parecía anticipar 24 de cada 100 partes; con campañas nuevas, solo 12. Por eso medimos siempre en campañas nuevas.
>
> Si no hubiéramos corregido esto, **habríamos concluido que el MC4 explica las retenciones**. Es justo lo contrario de lo que pasa.

*Por qué la planteamos así:* La guía pide explicar por qué creer el resultado. La mejor razón es mostrar los errores que encontramos y corregimos. Cada trampa se explica con un ejemplo sencillo, sin términos técnicos.

*De dónde sale:* Etiqueta de defecto (B1): Notebook 05. Desviación contra preset (73 %): Notebook 04, sección 1.1. Diámetro y campaña (24 → 12): Notebook 04, sección 3.1 (resultados/04_validacion_por_campana.csv).

**Preguntas que podrían hacer:**

- **¿Qué era exactamente la etiqueta automática?** Es una regla del sistema que marca un defecto cuando una medición del MC4, por ejemplo el ancho, sale de tolerancia. Como la regla usa las mismas mediciones que le dábamos al modelo, el modelo "adivinaba" perfecto. Al quitar esas mediciones, la detección bajó de 16 veces mejor que el azar a 9.
- **¿Cómo se dieron cuenta de las trampas?** Los resultados eran demasiado buenos para ser ciertos. Cuando un modelo acierta mucho, revisamos qué información está usando y si esa información de verdad estaría disponible antes del resultado.

## 9 · Por qué creerlo (1:00)
**Intentamos romper el resultado con cuatro métodos distintos y un examen final, y se sostuvo**

*Figura:* `figuras/09_robustez.png`

**Guion (lo que decimos):**

> **Con cuatro métodos distintos obtuvimos lo mismo:** **el MC4 casi no ayuda a anticipar.**
>
> **Cómo leer la gráfica:** a la izquierda, cada renglón es un método distinto: LightGBM como lo usamos, LightGBM con mejor ajuste, Ridge (una regresión lineal, lo más simple) y Random Forest (otro tipo de árboles). La barra es cuánto agrega el MC4: azul para el bending, naranja para la fuerza.
>
> **Ninguna barra azul pasa de 1.5**, y la naranja llega a 4 como máximo. **Cambie el método que cambie, el resultado se mantiene.**
>
> A la derecha están los 4 productos con más piezas. **Los dos puntos naranjas cerca de 17 son del grado C071TM**: ahí el MC4 sí ayuda a anticipar la fuerza. Es una pista, no una conclusión.
>
> En noviembre y diciembre se sostuvieron 4 de 5 hallazgos; el que no, está en la lámina R4.

*Por qué la planteamos así:* Contar lo que no se sostuvo y la excepción da más credibilidad que mostrar solo lo que salió bien. Los criterios del examen final se escribieron antes de abrirlo.

*De dónde sale:* Cuatro métodos: Notebook 09 (resultados/09_ajuste_hiperparametros.csv, 09_otros_algoritmos.csv, 09_residuo.csv). Excepción C071TM (+17 puntos en fuerza): resultados/09_por_producto.csv. Examen final: Notebook 08 (resultados/08_evaluacion_prueba.csv).

**Preguntas que podrían hacer:**

- **¿Qué son Ridge y Random Forest?** Ridge es una regresión lineal, el modelo más simple. Random Forest es otro método de árboles, distinto de LightGBM. Si con métodos tan distintos sale lo mismo, el resultado no depende del método.
- **¿Por qué el MC4 sí importa en el grado C071TM?** No lo sabemos. Solo 4 productos tienen suficientes piezas para hacer esta prueba, y dos de ellos son C071TM. Sería lo primero que revisaríamos con más datos.
- **¿Por qué falló en noviembre y diciembre lo del Skinpass?** No lo sabemos con certeza. Una posibilidad es que en esos meses cambiaran los operadores o la mezcla de productos. Por eso no basamos ninguna recomendación en el operador.

## 10 · Qué implica y qué no (1:30)
**Ajustar la receta según el MC4 tiene poco que ganar; si la fuerza causa defectos de forma, todavía no se puede saber**

- **Sí implica:** corregir el preset con datos del MC4 tiene poco margen de mejora
- **No implica** que el MC4 nunca importe: el tiempo de espera sí se nota
- **No sabemos** si bajar la fuerza reduciría los defectos de forma: van juntos (en modo Fuerza hay ~4 veces más probabilidad), pero no sabemos qué causa qué
- Falta un dato clave: no hay medición de planeza a la salida

**Guion (lo que decimos):**

> ¿Qué significa todo esto para la planta?
>
> Significa que **ajustar la receta del Skinpass según los datos del MC4 tiene poco que ganar**. Eso responde a la pregunta original.
>
> No significa que el MC4 no importe nunca: el tiempo de espera sí se nota.
>
> Y hay algo que no podemos afirmar. Las piezas con más fuerza, o las que corren en modo Fuerza, tienen más defectos de forma: en modo Fuerza, la probabilidad de un defecto de forma es unas 4 veces mayor que en modo Elongación, comparando el mismo producto. Pero **no sabemos si la fuerza causa el defecto** o si al rollo que ya venía mal se le aplica más fuerza. Las pruebas de control que hicimos no pasaron, y eso indica que falta información. Para saberlo haría falta medir la planeza a la salida, y hoy no se registra.

*Por qué la planteamos así:* Separar con claridad lo que se puede afirmar de lo que no evita que se tome una decisión con base en una relación que puede no ser causal.

*De dónde sale:* Modo Fuerza (razón de momios 3.85): Notebook 05 (resultados/05_logistica_forma.csv). Fuerza → forma, sin efecto una vez controlado, y pruebas de control fallidas: Notebook 06 (resultados/06_dml.csv). Sin planeza: Propuesta metodológica, ajuste 4, y Notebook 00.

**Preguntas que podrían hacer:**

- **¿Entonces dejamos de usar el modo Fuerza?** No. Puede ser que el modo Fuerza se elija justamente para los rollos que ya vienen difíciles; en ese caso no es el modo el que causa el defecto. Primero hay que registrar por qué se elige el modo Fuerza.
- **¿Qué son las "pruebas de control"?** Son preguntas cuya respuesta sabemos que debería ser cero. Por ejemplo, la fuerza no debería cambiar las retenciones por peso bajo, que dependen de la orden. Si el método encuentra un efecto ahí, nos avisa que hay algo que no estamos midiendo.
- **¿Qué haría falta para saber si la fuerza causa defectos?** Medir la planeza a la salida, pieza por pieza, y registrar los ajustes del operador. Con eso se puede comparar rollos que llegan igual y reciben fuerza distinta.

## 11 · Qué proponemos probar (2:00)
**Proponemos una prueba de 4 semanas: revisar en la planeación que cada rollo cabe en el peso de su orden**

- Cada semana, a la mitad de los rollos que exceden su orden (al azar, rollo por rollo) se les aplica la regla; la otra mitad sigue igual
- Con 4 semanas, si la regla reduce las retenciones a la mitad, lo detectamos 84 de cada 100 veces
- Vigilamos que no suban las retenciones por peso bajo ni los días de espera; si suben, se detiene la prueba
- Segundo cambio, más simple: ajustar el preset al inicio de cada campaña de rodillo y observarlo 12 semanas

**Guion (lo que decimos):**

> **Lo que proponemos validar es la regla de peso.** Funciona así: cada semana, de los rollos que exceden el peso de su orden, se elige al azar la mitad. A esos se les revisa en la planeación que quepan en su orden, dividiéndolos o reasignándolos. La otra mitad sigue como hoy.
>
> Así, al final se comparan dos grupos iguales salvo por la regla. Es la forma más limpia de saber si funciona.
>
> ¿Por qué al azar rollo por rollo y no por familia de producto? Porque una sola familia concentra el 31 % de los casos. Si sorteamos por familias, con pocas familias no podríamos ver nada: detectaríamos el efecto solo 11 de cada 100 veces. **Rollo por rollo lo detectamos 84 de cada 100 en cuatro semanas.**
>
> Ese 84 de cada 100 no lo elegimos a ojo: simulamos la prueba muchas veces sobre semanas reales de 2025. Si la regla reduce las retenciones a la mitad, con 4 semanas la prueba lo muestra claramente 84 de cada 100 veces; la meta habitual es 80. La gráfica está en el respaldo R6.
>
> Y para no causar otro problema, vigilamos las retenciones por peso bajo y los días de espera. Si suben, se detiene la prueba.
>
> Hay un segundo cambio, más sencillo: ajustar el preset de fuerza en las primeras piezas de cada campaña de rodillo, por el asentamiento que vimos en la lámina 6. Ese no necesita sorteo: se aplica y se observa durante 12 semanas, comparando contra el comportamiento de antes. Son 12 semanas porque hacen falta unas 160 campañas para ver el efecto con claridad.

*Por qué la planteamos así:* Proponemos probar el hallazgo con más impacto y más fácil de aplicar. La duración no la elegimos a ojo: simulamos la prueba sobre semanas reales de 2025.

*De dónde sale:* Diseño y potencia: Notebook 08, secciones 4 a 6 (resultados/08_potencia_A_por_rollo.csv: 0.84 en 4 semanas; resultados/08_potencia_A.csv: 0.11 por familia). Cambio en el preset al inicio de la campaña: Notebook 08 (resultados/08_potencia_D_monitoreo.csv).

**Preguntas que podrían hacer:**

- **¿Por qué sortear y no aplicar la regla a todos?** Porque si se aplica a todos y las retenciones bajan, no sabríamos si fue por la regla o por otra cosa: la temporada, la mezcla de productos o un cambio de personal. Con el sorteo, los dos grupos viven lo mismo y la única diferencia es la regla.
- **¿Qué necesita la planta para hacer la prueba?** Poder dividir o reasignar rollos en la planeación, una lista semanal de qué rollos entran a la regla y registrar qué se hizo con cada uno. No requiere cambiar equipo.
- **¿Y si no se puede sortear?** Se puede aplicar la regla y comparar contra las semanas anteriores, pero es menos confiable, porque cualquier otro cambio en esas semanas se confundiría con el efecto de la regla.
- **¿Qué significa "lo detectamos 84 de cada 100 veces"?** Si la regla de verdad reduce las retenciones a la mitad, una prueba de 4 semanas lo mostraría claramente en 84 de cada 100 repeticiones. La meta habitual es 80.

## 12 · Cierre (1:00)
**Lo que sabemos, lo que no sabemos y lo que lo resolvería**

- **Sabemos:** cómo llega el rollo del MC4 explica menos de 1.5 de cada 100 partes del bending; la espera entre líneas y el arranque del rodillo sí se notan
- **No sabemos:** si la fuerza o el modo Fuerza causan los defectos de forma
- **Lo resolvería:** la prueba de peso de 4 semanas, y empezar a registrar la planeza de salida, por qué se elige el modo Fuerza y los ajustes del operador

**Guion (lo que decimos):**

> Para cerrar, tres ideas.
>
> **Lo que sabemos:** lo que trae el rollo del MC4 casi no ayuda a anticipar el Skinpass. Lo que sí pesa es el arranque del rodillo y el tiempo de espera.
>
> **Lo que no sabemos:** si la fuerza alta causa los defectos de forma.
>
> **Lo que proponemos:** una prueba de 4 semanas con la regla de peso, y empezar a medir la planeza de salida.
>
> Gracias. Con gusto respondemos sus preguntas.

*Por qué la planteamos así:* La guía pide terminar con tres frases: qué es verdad, qué no se sabe y qué lo resolvería. Terminamos en "proponemos validar", sin prometer resultados que todavía no se han probado.

*De dónde sale:* Guía de la presentación ("las tres frases"). Síntesis de los notebooks 04 a 09. Datos que faltan: Notebook 08, sección 6.

**Preguntas que podrían hacer:**

- **Si tuvieran más tiempo, ¿qué harían primero?** Tres cosas: revisar el grado C071TM, donde el MC4 sí parece importar; estudiar con metalurgia por qué la espera aumenta la fuerza; y, cuando haya planeza medida, volver a preguntar si la fuerza causa defectos de forma.

## R1 · Respaldo (si preguntan)
**¿Por qué comparar dentro del mismo producto? El preset de fuerza se equivoca distinto en cada producto, y depende del espesor**

*Figura:* `figuras/02_sesgo_producto.png`

**Guion (lo que decimos):**

> **Encontramos que** el preset de fuerza se equivoca distinto en cada producto, y depende del espesor.
>
> **Cómo leer la gráfica:** a la izquierda, cuántos productos tienen cada nivel de error en el preset de fuerza (68 productos). A la derecha, ese error contra el espesor; cada punto es un producto.
>
> **En la mayoría, la fuerza real queda por debajo de la programada.** Además, **los productos delgados se pasan y los gruesos se quedan cortos**.
>
> Por eso comparamos dentro del mismo producto: si no, este error parecería un efecto del MC4.

*Por qué la planteamos así:* Justifica la decisión de la lámina 3 con datos.

*De dónde sale:* Notebook 02, sección 8 (resultados/02_sesgo_preset_fuerza_por_producto.csv).

**Preguntas que podrían hacer:**

- **¿Por qué el preset de fuerza se queda corto en los productos gruesos?** No sabemos cómo calcula el preset el modelo del Skinpass; no está en los datos. Lo dejamos como pregunta para Ternium en el documento de preguntas al socio formador.

## R2 · Respaldo (si preguntan)
**Sí había variación del MC4 que pudiera explicar algo: la corona cambia mucho entre rollos del mismo producto**

*Figura:* `figuras/01_varianza_grupos.png`

**Guion (lo que decimos):**

> **Encontramos que** el MC4 sí varía entre rollos del mismo producto; simplemente no se refleja en el Skinpass.
>
> **Cómo leer la gráfica:** cada renglón es una variable y cada columna, una forma de agrupar las piezas. El número es qué porcentaje de las diferencias explica ese grupo. La última columna es lo que queda dentro del mismo producto.
>
> **La desviación de fuerza tiene 84 en "Producto"**: casi todo depende del producto. Por eso comparamos dentro de producto.
>
> **La corona tiene 91 dentro de producto**: el MC4 sí varía entre rollos del mismo producto; simplemente no se refleja en el Skinpass.

*Por qué la planteamos así:* Descarta una explicación alternativa del hallazgo 1.

*De dónde sale:* Notebook 01, sección 6 (resultados/01_varianza_entre_dentro.csv).

## R3 · Respaldo (si preguntan)
**Cómo cambian la fuerza y el bending a lo largo de una campaña de rodillo**

*Figura:* `figuras/07_posicion_esfuerzo.png`

**Guion (lo que decimos):**

> **Encontramos que** la fuerza arranca baja en cada campaña de rodillo y que el bending baja a lo largo de la campaña.
>
> **Cómo leer la gráfica:** cinco paneles. En el eje horizontal está la posición de la pieza en la campaña. Cada punto es la diferencia en kN contra las piezas 21 a 40; por eso ahí vale cero.
>
> [Fuerza real.] **Arranca 78 kN abajo y se normaliza hacia la pieza 20**: es el asentamiento del rodillo.
>
> [Bending real y programado.] **Bajan juntos**: la baja del bending viene de la receta.

*Por qué la planteamos así:* Detalle del hallazgo 2.

*De dónde sale:* Notebook 07 (resultados/07_posicion_campana.csv, 07_vida_rodillo.csv, 07_placebo.csv).

## R4 · Respaldo (si preguntan)
**El examen final de noviembre y diciembre: criterios escritos antes de abrirlo**

- Peso: 60.8 % retenidos sin dividir contra 0.3 % divididos · **se sostiene**
- El MC4 no mejora la predicción del bending · **se sostiene**
- Los datos del Skinpass sí la mejoran · **no se sostiene** (−6.1)
- Arranque del rodillo: −156 kN · **se sostiene**
- Espera → más fuerza: +66 kN · **se sostiene**

**Guion (lo que decimos):**

> Aquí está el examen completo. Antes de abrir noviembre y diciembre escribimos cinco afirmaciones y qué resultado contaría como "se sostiene".
>
> Uno: el 60.8 % de los rollos que exceden su orden y no se dividen se retuvo, contra 0.3 % de los que sí se dividieron. Se sostiene.
>
> Dos: el MC4 no mejoró la predicción del bending; incluso la empeoró 1.2 puntos. Se sostiene.
>
> Tres: esperábamos que los datos del Skinpass sí la mejoraran, pero la empeoraron 6.1 puntos. No se sostiene, y lo reportamos.
>
> Cuatro: en las primeras piezas de la campaña, la desviación de fuerza fue 156 kN más baja, aún más que en el resto del año. Se sostiene.
>
> Cinco: la espera entre líneas subió la desviación de fuerza 66 kN por cada ~4 días, un poco más que los 49 del resto del año. Se sostiene.
>
> Una aclaración honesta: la tasa de retención por peso de noviembre y diciembre la consultamos al diseñar la prueba, así que ese punto no fue totalmente "a ciegas". Los otros cuatro sí.

*Por qué la planteamos así:* Transparencia sobre el examen final.

*De dónde sale:* Notebook 08, sección 2 (resultados/08_evaluacion_prueba.csv).

**Preguntas que podrían hacer:**

- **¿Por qué escribir los criterios antes?** Para no acomodar la interpretación al resultado. Si decides después qué cuenta como éxito, casi todo se puede presentar como éxito.

## R5 · Respaldo (si preguntan)
**¿Por qué no decimos que la fuerza causa defectos? Al controlar lo demás, el efecto desaparece y las pruebas de control fallan**

*Figura:* `figuras/06_dml.png`

**Guion (lo que decimos):**

> **Encontramos que** la fuerza alta va junto con más defectos de forma, pero al controlar lo demás el efecto desaparece.
>
> **Cómo leer la gráfica:** cada renglón responde "si subo esta variable, ¿cuánto cambia la probabilidad de un defecto?". La X negra es la comparación simple; el punto es nuestro método, que controla lo demás.
>
> [Primer renglón.] **La comparación simple dice que más fuerza va con más defectos; nuestro método da cero.**
>
> [Renglones grises.] Son pruebas de control que deberían dar cero, y no dan cero: **falta información, por eso no afirmamos causa**.
>
> A la derecha, la espera: unos +49 kN por cada ~4 días (margen de 40 a 59).

*Por qué la planteamos así:* Respalda la lámina 10.

*De dónde sale:* Notebook 06 (resultados/06_dml.csv).

## R6 · Respaldo (si preguntan)
**El patrón del peso se repitió en noviembre y diciembre, y con 4 semanas de prueba se podría confirmar**

*Figura:* `figuras/08_intervencion_A.png`

**Guion (lo que decimos):**

> **Encontramos que** el patrón se repite en los dos periodos, y que una prueba de 4 semanas bastaría para confirmarlo.
>
> **Cómo leer la gráfica:** a la izquierda, el porcentaje de piezas retenidas por exceso de peso en tres grupos; gris, enero a octubre; rojo, noviembre y diciembre. A la derecha, semanas de prueba contra la probabilidad de que la prueba demuestre el efecto.
>
> [Izquierda.] Sin dividir: 48.7 % y 60.8 %. Divididos: 0.3 % en los dos periodos. Si el rollo cabe en su orden, prácticamente nunca se retiene por peso.
>
> [Derecha.] **Si la regla reduce las retenciones a la mitad (línea naranja), con 4 semanas lo veríamos 84 de cada 100 veces.** Por familias de producto (PRAM) sería solo 11 de cada 100.

*Por qué la planteamos así:* Es la gráfica original del Notebook 08. Sale de la lámina 7 para que esa lámina tenga un solo mensaje; aquí queda para quien pregunte por el periodo de prueba o por la duración del ensayo.

*De dónde sale:* Notebook 08 (figuras/08_intervencion_A.png; resultados/08_evaluacion_prueba.csv, 08_potencia_A_por_rollo.csv, 08_potencia_A.csv).
