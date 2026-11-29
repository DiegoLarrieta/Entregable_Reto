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
> Cuando revisamos por qué se retenían, nos llevamos una sorpresa: el 41 % de lo retenido no fue por un defecto del acero, sino porque el rollo pesaba más o menos de lo que pedía la orden. Por eso, desde el principio, separamos esas retenciones administrativas de los defectos físicos.
>
> El tercer número, 57,099, es nuestra base de trabajo. Para saber si lo que pasa en el Skinpass viene del Molino Caliente, primero hay que saber de qué rollo salió cada pieza. Unimos cada pieza del Skinpass con su rollo del MC4 usando el número de material, que es el mismo en las dos líneas. De las 58,786 piezas que pasaron por el Skinpass en 2025, logramos unir 57,099, el 97 %.
>
> Ese 97 % importa: significa que casi no perdimos información al unir las dos líneas. Todo lo que les vamos a mostrar sale de esas 57,099 piezas.

*Por qué la planteamos así:* El problema no lo inventamos: es la pregunta que Ternium planteó al inicio del reto. Las cifras de retención vienen de la Propuesta de Validación Metodológica, y las comprobamos una por una contra los datos (todas coinciden). Mostramos el 41 % porque cambia la forma de ver el problema: no todo lo retenido es un problema de calidad.

*De dónde sale:* Pregunta: reto de Ternium (docs/entregas/entrega1). 4,415 piezas, 82,510 t y 1,846 piezas por peso: Propuesta metodológica, comprobadas en el Notebook 00 (resultados/00_cifras_propuesta.csv). 57,099 de 58,786 piezas unidas por el número de material (Material Salida MC4 = Material Entrada SKP): Notebook 00.

**Preguntas que podrían hacer:**

- **¿Qué pasó con el otro 3 %? ¿Por qué no lo pudieron unir?** Son 1,687 piezas y las revisamos por grupos. 1,059 (el 63 %) pasaron por el Skinpass en los primeros días de enero (la mitad, en los primeros 2 días). Vienen de rollos que se laminaron en el MC4 en diciembre de 2024, y nuestros datos del MC4 empiezan el 31 de diciembre de 2024: su rollo existe, pero no está en la base. 75 tienen un número de material con otra numeración (empieza con 2B o 3B en lugar de 4A); lo más probable es que vengan de otra línea y nunca pasaron por el MC4 de Pesquería. Las 553 restantes son en su mayoría reprocesos (63 %), piezas que vuelven a entrar al Skinpass y probablemente traen un número nuevo, que ya no es el del rollo original del MC4. Esto último es nuestra lectura de los datos; habría que confirmarlo con Ternium.
- **¿Ese 3 % cambia los resultados?** Muy poco, pero lo reportamos. En esas piezas hay más retenciones (20 % contra 7.5 % en general) porque muchas son reprocesos. En total contienen 343 de las 4,415 retenciones (7.8 %). Como comparamos dentro del mismo producto y la mayoría son de enero o reprocesos, no esperamos que cambie la conclusión sobre el MC4.
- **¿Por qué separar las retenciones por peso de las de defecto?** Porque no son un problema del acero. Según la Propuesta metodológica, entre el 70 y el 80 % de los rollos retenidos por peso sí cumplían su tolerancia en el MC4. Si las mezclamos con los defectos, parecería que el MC4 causa defectos cuando en realidad es un tema de planeación.
- **Si el MC4 hace casi 150 mil rollos, ¿por qué solo 58 mil piezas en el Skinpass?** Porque no todos los rollos del MC4 van al Skinpass; muchos van a otros destinos. Y un rollo puede dar más de una pieza en el Skinpass: las 57,099 piezas unidas vienen de 48,143 rollos.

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

**Preguntas que podrían hacer:**

- **¿Por qué no usaron la velocidad, la rugosidad del rodillo o la planeza?** Porque no existen en la base. Las columnas de forma final, código de forma, reflectividad e intensidad tienen 0 registros, y no hay velocidad ni rugosidad. Es una de las limitaciones principales y por eso, al final, recomendamos empezar a registrarlas.
- **¿Qué cuenta como "mismo producto"?** Misma norma, mismo grado de salida, misma familia (PRAM) y mismo rango de espesor. Es la combinación que define cómo se programa el Skinpass.
- **¿Por qué el análisis de esfuerzo es solo en modo Elongación?** Porque en modo Fuerza el preset de fuerza viene en 0: no hay un valor programado contra el cual medir la desviación. Esas piezas sí entran en el análisis de defectos.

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
> Para no engañarnos, siempre medimos con campañas de rodillo que el modelo no había visto. En 2025 hubo 581 campañas: el modelo aprende con unas y lo calificamos con otras que nunca vio. Así no puede "memorizar" una campaña.
>
> Además, dejamos noviembre y diciembre guardados como un examen final. No los usamos para nada hasta terminar.

*Por qué la planteamos así:* Esta lámina no estaba en el borrador anterior. La agregamos porque sin ella el público no sabe qué significa "explica poco". Evitamos términos como R² y usamos "cuánto mejora la predicción".

*De dónde sale:* Modelos anidados M1 a M4: Notebook 04. Prueba por campaña: Notebook 04, sección 3.1. Noviembre y diciembre reservados: Notebook 03 (particiones) y Notebook 08.

**Preguntas que podrían hacer:**

- **¿Qué tipo de modelo usaron?** El principal es LightGBM, un método que combina muchos árboles de decisión; es de los más usados para datos de planta porque capta relaciones no lineales. Para no depender de él, repetimos todo con modelos más simples (regresión) y con otro tipo de árboles (lámina 9).
- **¿Por qué no entrenar con todo el año?** Porque entonces no tendríamos un examen honesto. Si el modelo ya vio noviembre y diciembre, no podemos saber si funciona con datos nuevos.
- **¿Por qué calificar con campañas que el modelo no vio, y no con piezas al azar?** Porque las piezas de una misma campaña se parecen mucho. Si mezclamos piezas al azar, el modelo reconoce la campaña y parece que acierta, pero solo está memorizando. Es la trampa 3 de la lámina 8.

## 5 · Hallazgo 1 (2:00)
**Saber cómo llegó el rollo del MC4 casi no ayuda a anticipar cuánto corrige el Skinpass**

*Figura:* `figuras/04_validacion_campana.png`

**Guion (lo que decimos):**

> Este es el resultado central. Primero, cómo leer la gráfica.
>
> Hay dos paneles. El de la izquierda es el bending y el de la derecha es la fuerza. En los dos medimos la desviación: cuánto se alejó lo real de lo programado.
>
> Cada par de barras es un modelo, de izquierda a derecha. "M1 controles" solo conoce el producto y la orden: espesor, ancho, peso y si el rollo se dividió. "M2 + MC4" le agrega todo lo del Molino Caliente. "M3 + Skinpass" le agrega lo del Skinpass: rodillo, operador y campaña. "M4 completo" tiene todo junto. "M3 sin operador" y "M3 sin diámetros" quitan una pieza a la vez, para ver cuál pesa.
>
> La altura de la barra dice qué tanto de las diferencias entre rollos del mismo producto logra anticipar el modelo, de 0 a 100. La barra gris es una prueba más fácil. La azul es la prueba estricta, con campañas de rodillo que el modelo nunca vio, y es la que vale.
>
> Ahora el resultado, en el panel izquierdo. Piensen en todas las diferencias de bending entre rollos del mismo producto como 100 partes. [Señalar la barra azul de "M2 + MC4".] Al agregar el MC4, la barra azul casi no se mueve: anticipa menos de 1.5 de esas 100 partes. [Señalar la barra azul de "M3 + Skinpass".] Al agregar el Skinpass, sube a unas 12.
>
> [Señalar "M3 sin operador".] Si quitamos al operador, la barra azul cae por debajo de cero. Eso quiere decir que, de lo que aporta el Skinpass, lo que más pesa es el operador.
>
> [Panel derecho.] En la fuerza, el primer modelo ya anticipa unas 27 de cada 100 partes, porque el espesor y el ancho de la orden ya dicen mucho. Agregar el MC4 sube menos de 1 punto.
>
> Con los defectos pasa lo mismo: agregar el MC4 no mejora la predicción de las retenciones por defecto físico.
>
> Y el examen final de noviembre y diciembre lo confirma: ahí el MC4 tampoco ayudó.
>
> Importante: decimos que el MC4 no ayuda a anticipar. No decimos que el MC4 nunca importe.

*Por qué la planteamos así:* Es la respuesta directa a la pregunta, por eso va antes de la mitad de la presentación. Traducimos "puntos de R²" a "partes de 100" para que se entienda sin estadística.

*De dónde sale:* Notebook 04, sección 3.1 (resultados/04_validacion_por_campana.csv): MC4 +1.3, Skinpass +11.8 en campañas no vistas. Defectos: Notebook 05 (resultados/05_gbdt_anidados.csv). Examen final: Notebook 08, H2 (−1.2).

**Preguntas que podrían hacer:**

- **¿Entonces la corona y las temperaturas del MC4 no importan?** No decimos eso. Decimos que la variación que hubo en 2025, dentro de un mismo producto, no ayuda a anticipar cuánto corrige el Skinpass. Puede ser que esas diferencias sean demasiado pequeñas para notarse, o que el control del Skinpass ya las compense. Con estos datos no podemos distinguir entre las dos.
- **Si el Skinpass anticipa 12 de 100, ¿qué pasa con las otras 88?** No se pueden anticipar con los datos que hay. Faltan cosas que probablemente explican mucho: la planeza real de la lámina, los ajustes que hace el operador y la velocidad. Por eso recomendamos registrarlas.
- **¿Y para los defectos, cuánto mejora el MC4?** Nada. Por ejemplo, en la etiqueta automática de defectos el modelo sin MC4 detecta 9.7 veces mejor que el azar; al agregar el MC4 queda en 9.3. En las retenciones que registra el inspector tampoco mejora.

## 6 · Hallazgo 2 (1:30)
**Lo que sí se nota: el inicio de cada campaña de rodillo y el tiempo que el rollo espera**

- **−78 kN** menos fuerza en las primeras 10 piezas de una campaña de rodillo
- **≈130 kN** que baja el bending a lo largo de la campaña
- **+49 kN** más fuerza de lo previsto por cada ~4 días que el rollo espera entre el MC4 y el Skinpass

**Guion (lo que decimos):**

> Si no es el MC4, ¿qué mueve el esfuerzo del Skinpass? Encontramos dos cosas.
>
> La primera es el rodillo. [Primer número.] En las primeras 10 piezas de cada campaña, la fuerza real es unos 78 kN más baja que en las piezas 21 a 40 de esa misma campaña: el rodillo nuevo todavía se está asentando. El preset no anticipa ese arranque, y ajustarlo es fácil.
>
> [Segundo número.] El bending, en cambio, empieza alto y va bajando. Entre el arranque y la pieza 80, más o menos, baja unos 130 kN. Esa baja sí viene del preset: el bending programado también baja, así que parece una práctica de operación.
>
> [Tercer número.] La segunda es el tiempo de espera. Un rollo espera en promedio entre 5 y 7 días entre el MC4 y el Skinpass. Entre más días espera, más fuerza necesita de la que el preset preveía: unos 49 kN más por cada 4 días, aproximadamente.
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

*Figura:* `figuras/08_intervencion_A.png`

**Guion (lo que decimos):**

> Ahora, la oportunidad más grande que encontramos.
>
> Panel izquierdo. Dividimos los rollos en tres grupos: los que caben en el peso de su orden, los que exceden ese peso y no se dividen, y los que lo exceden y sí se dividen. La altura de la barra es el porcentaje de piezas retenidas por exceso de peso. La barra gris es de enero a octubre; la roja, del examen de noviembre y diciembre.
>
> [Señalar la barra del centro.] Cuando un rollo pesa más de lo que pide su orden y no se divide, se retiene casi la mitad de las veces: 48.7 % de enero a octubre y 60.8 % en noviembre y diciembre. [Señalar la derecha.] Si se divide, baja a 0.3 %. [Señalar la izquierda.] Y si cabe en su orden, prácticamente nunca se retiene por peso.
>
> El panel derecho lo retomamos en la lámina 11. Muestra cuántas semanas de prueba harían falta para comprobarlo.
>
> Si se hubiera revisado en la planeación que cada rollo cabe en el peso de su orden, se habrían podido evitar hasta unas 790 retenciones y 19,700 toneladas en diez meses. Es un máximo: supone que todos esos rollos se podían dividir o reasignar.
>
> También hay un costo: por cada 100 rollos que se dividen aparecen unas 3 retenciones por peso bajo. A cambio se evitan unas 48 por peso alto.

*Por qué la planteamos así:* Viene de separar las retenciones por peso de las de defecto (lámina 2). Sin esa separación, esta oportunidad habría quedado escondida dentro de "calidad". Mostramos el costo para no vender solo la parte buena.

*De dónde sale:* Notebook 05, sección 5 (oportunidad: ~790 retenciones, ~19,700 t). Notebook 08, H1 (resultados/08_evaluacion_prueba.csv: 60.8 % contra 0.10 %) y sección 4 (balance: −48 / +3 por cada 100).

**Preguntas que podrían hacer:**

- **¿Por qué no se dividen esos rollos?** No lo sabemos: el motivo no se registra. Es uno de los datos que pedimos empezar a guardar, porque sin él no sabemos cuántos de esos rollos realmente se podían dividir.
- **¿Las 790 retenciones son seguras?** No; es el máximo posible. Supone que todos los rollos que exceden su orden se podían dividir o reasignar. El número real será menor, y la prueba de la lámina 11 sirve justamente para medirlo.
- **¿Dividir no crea otro problema?** Sí, un poco: al dividir, algunas piezas quedan por debajo del peso mínimo. Por cada 100 rollos que se dividen aparecen unas 3 retenciones por peso bajo, pero se evitan unas 48 por peso alto. Por eso la prueba vigila ese efecto.
- **¿Por qué en noviembre y diciembre fue peor, 61 %?** No lo investigamos a fondo. Lo importante es que el patrón se mantuvo en datos que no usamos para encontrarlo: los que no se dividen se retienen mucho y los que se dividen, casi nunca.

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
> Dos: la desviación es lo real menos lo programado. Si le das al modelo lo programado, "explica" la desviación por pura resta: parecía que el Skinpass explicaba 73 de cada 100 partes del bending, y era aritmética. Lo separamos.
>
> Tres: el diámetro del rodillo identificaba cada campaña, así que el modelo memorizaba en vez de aprender. En la prueba fácil, el Skinpass parecía anticipar 24 de cada 100 partes; con campañas nuevas, solo 12. Por eso medimos siempre en campañas nuevas.
>
> Si no hubiéramos corregido esto, habríamos concluido que el MC4 explica las retenciones. Es justo lo contrario de lo que pasa.

*Por qué la planteamos así:* La guía pide explicar por qué creer el resultado. La mejor razón es mostrar los errores que encontramos y corregimos. Cada trampa se explica con un ejemplo sencillo, sin términos técnicos.

*De dónde sale:* Etiqueta de defecto (B1): Notebook 05. Desviación contra preset (73 %): Notebook 04, sección 1.1. Diámetro y campaña (24 → 12): Notebook 04, sección 3.1 (resultados/04_validacion_por_campana.csv).

**Preguntas que podrían hacer:**

- **¿Qué era exactamente la etiqueta automática?** Es una regla del sistema que marca un defecto cuando una medición del MC4, por ejemplo el ancho, sale de tolerancia. Como la regla usa las mismas mediciones que le dábamos al modelo, el modelo "adivinaba" perfecto. Al quitar esas mediciones, la detección bajó de 16 veces mejor que el azar a 9.
- **¿Cómo se dieron cuenta de las trampas?** Los resultados eran demasiado buenos para ser ciertos. Cuando un modelo acierta mucho, revisamos qué información está usando y si esa información de verdad estaría disponible antes del resultado.

## 9 · Por qué creerlo (1:00)
**Intentamos romper el resultado con cuatro métodos distintos y un examen final, y se sostuvo**

*Figura:* `figuras/09_robustez.png`

**Guion (lo que decimos):**

> También intentamos romper nuestro propio resultado.
>
> Panel izquierdo. Cada renglón es una forma distinta de medir cuánto aporta el MC4. Arriba, el modelo original. Debajo, el mismo modelo con mejor ajuste, luego dos tipos de modelo distintos (Ridge, que es una regresión sencilla, y Random Forest). Al final, dos pruebas de "residuo": darle el MC4 solo a lo que el modelo del Skinpass no pudo explicar. La barra azul es el bending y la naranja, la fuerza. La barra mide cuántas partes de cada 100 agrega el MC4.
>
> En el bending, ninguna barra azul pasa de 1.5. En las de residuo incluso quedan negativas: agregar el MC4 empeora la predicción. En la fuerza, la barra más alta llega a 4 de cada 100, con Ridge. Es poco.
>
> Panel derecho. Repetimos la prueba en los 4 productos con más piezas; cada punto es un producto. En el bending, los puntos quedan entre −8 y +3, sin un patrón claro. En la fuerza hay dos puntos a la derecha, cerca de 17: son dos productos del grado C071TM, donde el MC4 sí ayuda a anticipar la fuerza. Pero son solo dos productos, así que es una pista para revisar, no una conclusión.
>
> Y en el examen de noviembre y diciembre, cuatro de cinco hallazgos se sostuvieron. Uno no: ahí los datos del Skinpass, como el operador, tampoco mejoraron la predicción del bending. Lo decimos tal cual. El detalle está en la lámina de respaldo R4.

*Por qué la planteamos así:* Contar lo que no se sostuvo y la excepción da más credibilidad que mostrar solo lo que salió bien. Los criterios del examen final se escribieron antes de abrirlo.

*De dónde sale:* Cuatro métodos: Notebook 09 (resultados/09_ajuste_hiperparametros.csv, 09_otros_algoritmos.csv, 09_residuo.csv). Excepción C071TM (+17 puntos en fuerza): resultados/09_por_producto.csv. Examen final: Notebook 08 (resultados/08_evaluacion_prueba.csv).

**Preguntas que podrían hacer:**

- **¿Qué son Ridge y Random Forest?** Ridge es una regresión lineal, el modelo más simple. Random Forest es otro método de árboles, distinto de LightGBM. Si con métodos tan distintos sale lo mismo, el resultado no depende del método.
- **¿Por qué el MC4 sí importa en el grado C071TM?** No lo sabemos. Solo 4 productos tienen suficientes piezas para hacer esta prueba, y dos de ellos son C071TM. Sería lo primero que revisaríamos con más datos.
- **¿Por qué falló en noviembre y diciembre lo del Skinpass?** No lo sabemos con certeza. Una posibilidad es que en esos meses cambiaran los operadores o la mezcla de productos. Por eso no basamos ninguna recomendación en el operador.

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
> Y hay algo que no podemos afirmar. Las piezas con más fuerza, o las que corren en modo Fuerza, tienen más defectos de forma: en modo Fuerza, la probabilidad de un defecto de forma es unas 4 veces mayor que en modo Elongación, comparando el mismo producto. Pero no sabemos si la fuerza causa el defecto o si al rollo que ya venía mal se le aplica más fuerza. Las pruebas de control que hicimos no pasaron, y eso indica que falta información. Para saberlo haría falta medir la planeza a la salida, y hoy no se registra.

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

> Lo que proponemos validar es la regla de peso. Funciona así: cada semana, de los rollos que exceden el peso de su orden, se elige al azar la mitad. A esos se les revisa en la planeación que quepan en su orden, dividiéndolos o reasignándolos. La otra mitad sigue como hoy.
>
> Así, al final se comparan dos grupos iguales salvo por la regla. Es la forma más limpia de saber si funciona.
>
> ¿Por qué al azar rollo por rollo y no por familia de producto? Porque una sola familia concentra el 31 % de los casos. Si sorteamos por familias, con pocas familias no podríamos ver nada: detectaríamos el efecto solo 11 de cada 100 veces. Rollo por rollo lo detectamos 84 de cada 100 en cuatro semanas.
>
> Ese 84 de cada 100 sale del panel derecho de la lámina 7. Simulamos la prueba sobre semanas reales de 2025: la línea naranja supone que la regla reduce las retenciones a la mitad y cruza la meta de 80 de cada 100 en la cuarta semana.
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

**Preguntas que podrían hacer:**

- **Si tuvieran más tiempo, ¿qué harían primero?** Tres cosas: revisar el grado C071TM, donde el MC4 sí parece importar; estudiar con metalurgia por qué la espera aumenta la fuerza; y, cuando haya planeza medida, volver a preguntar si la fuerza causa defectos de forma.

## R1 · Respaldo (si preguntan)
**¿Por qué comparar dentro del mismo producto? El preset de fuerza se equivoca distinto en cada producto, y depende del espesor**

*Figura:* `figuras/02_sesgo_producto.png`

**Guion (lo que decimos):**

> Si nos preguntan por qué insistimos en comparar dentro del mismo producto, esta es la razón.
>
> Panel izquierdo. Cada barra cuenta productos. El eje horizontal dice cuánto se aleja, en promedio, la fuerza real de la programada en ese producto, en porcentaje. Revisamos los 68 productos con más de 200 piezas. La mayoría está a la izquierda del cero: la fuerza real queda por debajo de la programada. La mitad de los productos queda entre −26 % y −5 %, y los extremos van de −40 % a +42 %.
>
> Panel derecho. Cada punto es un producto; entre más grande, más piezas tiene. En el eje horizontal está el espesor. Los productos más delgados, de menos de unos 2.3 mm, tienden a quedar arriba del cero, y los gruesos, abajo. O sea, el error del preset depende del espesor.
>
> Si mezcláramos productos, ese error parecería un efecto del MC4. Por eso comparamos siempre dentro del mismo producto.

*Por qué la planteamos así:* Justifica la decisión de la lámina 3 con datos.

*De dónde sale:* Notebook 02, sección 8 (resultados/02_sesgo_preset_fuerza_por_producto.csv).

**Preguntas que podrían hacer:**

- **¿Por qué el preset de fuerza se queda corto en los productos gruesos?** No sabemos cómo calcula el preset el modelo del Skinpass; no está en los datos. Lo dejamos como pregunta para Ternium en el documento de preguntas al socio formador.

## R2 · Respaldo (si preguntan)
**Sí había variación del MC4 que pudiera explicar algo: la corona cambia mucho entre rollos del mismo producto**

*Figura:* `figuras/01_varianza_grupos.png`

**Guion (lo que decimos):**

> Si nos preguntan "¿y si el MC4 no explica nada porque no varía?", esta tabla lo responde.
>
> Cada renglón es una variable. Las primeras son del Skinpass (desviación de fuerza, de bending, fuerza real, elongación) y las demás, del MC4 (corona, acuñamiento, errores de ancho, espesor y temperatura). Cada columna es una forma de agrupar las piezas: por producto, por familia (PRAM), por programa del MC4, por programa del Skinpass y por campaña. El número dice qué porcentaje de las diferencias se explica solo con saber a qué grupo pertenece la pieza. Más oscuro, más alto.
>
> La última columna, a la derecha de la línea naranja, es lo que queda dentro del mismo producto. Ahí vemos dos cosas. La desviación de fuerza tiene 84 en "Producto": casi todo depende del producto, y por eso comparamos dentro de producto. Y las variables del MC4 tienen números altos en la última columna, por ejemplo la corona con 91: varían mucho entre rollos del mismo producto.
>
> O sea, había variación del MC4 que podría haber explicado algo. Simplemente no se refleja en el Skinpass.

*Por qué la planteamos así:* Descarta una explicación alternativa del hallazgo 1.

*De dónde sale:* Notebook 01, sección 6 (resultados/01_varianza_entre_dentro.csv).

## R3 · Respaldo (si preguntan)
**Cómo cambian la fuerza y el bending a lo largo de una campaña de rodillo**

*Figura:* `figuras/07_posicion_esfuerzo.png`

**Guion (lo que decimos):**

> Si nos preguntan por el rodillo, aquí está el detalle.
>
> Son cinco paneles: desviación de fuerza, desviación de bending, fuerza real, bending real y bending programado. En el eje horizontal está la posición de la pieza dentro de la campaña, en tramos: piezas 1 a 10, 11 a 20 y así. El tramo de referencia es el de las piezas 21 a 40, por eso ahí todo vale cero. Cada punto dice cuánto más o menos kN hay en ese tramo comparado con la referencia, y la banda sombreada es el margen de error.
>
> Comparamos cada pieza contra las de su misma campaña, con el mismo producto y ancho y el mismo operador. Así el efecto no se confunde con nada de eso.
>
> [Tercer panel.] La fuerza real arranca unos 78 kN abajo en las primeras 10 piezas y se normaliza hacia la pieza 20: ese es el asentamiento. [Primer panel.] Como el preset no lo anticipa, la desviación de fuerza arranca todavía más abajo, unos 98 kN.
>
> [Cuarto y quinto panel.] El bending real y el programado bajan juntos durante la campaña, de unos +86 a unos −45 kN. O sea, la baja del bending viene de la receta.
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

> Aquí está el examen completo. Antes de abrir noviembre y diciembre escribimos cinco afirmaciones y qué resultado contaría como "se sostiene".
>
> Uno: el 60.8 % de los rollos que exceden su orden y no se dividen se retuvo, contra 0.10 % de los que sí se dividieron. Se sostiene.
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

> Si nos preguntan por qué no decimos que la fuerza causa defectos, esta es la gráfica.
>
> Panel izquierdo. Cada renglón es una pregunta del tipo "si subo esta variable, ¿cuánto cambia la probabilidad de un defecto?". El eje está en puntos porcentuales; como referencia, la probabilidad base de un defecto de forma es de 0.24 %. La X negra es la comparación simple, sin controlar nada. El punto de color es nuestro método, que sí controla producto, MC4, campaña y lo demás; la línea es su margen de error.
>
> [Primer renglón.] En la comparación simple, más fuerza va con más defectos: la X está a la derecha. Con nuestro método, el punto cae en cero. El bending y la corona tampoco dan un efecto claro: sus líneas cruzan el cero.
>
> [Dos últimos renglones, en gris.] Estas son pruebas de control. Le preguntamos al método por relaciones que no deberían existir, como fuerza contra defectos metalúrgicos o contra retención por peso bajo. Debería dar cero, y no da cero. Eso nos dice que falta información, y por eso no afirmamos causa.
>
> Panel derecho. Es el efecto de los días de espera sobre la desviación de fuerza: unos 49 kN por cada ~4 días, con un margen de 40 a 59. Este lo consideramos más sólido, pero no perfecto. De sus dos pruebas de control, una dio cero. La otra dio un efecto muy pequeño, de 0.02 puntos de corona relativa, que no debería existir.

*Por qué la planteamos así:* Respalda la lámina 10.

*De dónde sale:* Notebook 06 (resultados/06_dml.csv).
