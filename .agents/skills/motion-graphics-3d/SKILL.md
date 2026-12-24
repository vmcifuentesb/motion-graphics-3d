---
name: motion-graphics-3d
description: Crea y edita videos de motion graphics 3D estilo FORMA en Blender con Python, Cycles y FFmpeg. Úsala para animaciones de producto, explicaciones visuales, despieces, montaje paso a paso o pedidos de otro video como FORMA sobre cualquier tema. Distingue las consultas de viabilidad de los encargos de producción. No la actives para edición de video convencional ni para una imagen fija aislada.
---

# Motion Graphics 3D · FORMA

Interpreta la intención. Para una pregunta de viabilidad, ofrece un desglose concreto y estima el coste si hay mediciones. Para un encargo de video, lleva el trabajo hasta el MP4 comprobado y las fuentes editables. Respeta el idioma, formato, duración, referencias y activos pedidos. Si no se especifican, toma como punto de partida español, 4:5, 1080 × 1350, 30 fps y sin audio. Para audio solicitado usa el recurso de audio habilitado o material autorizado.

## Narrativa

- Define qué debe comprender el espectador al final. Escribe un plan JSON por versión con fps enteros, width, height pares, seconds y shots con title, seconds y action. Consulta [el ejemplo de montaje de PC](references/pc.json) para procesos. Sus piezas son ilustrativas. Comprueba el manual del modelo cuando importen la compatibilidad, los conectores o el orden de instalación.
- Para secuencias de montaje conserva una jerarquía acumulativa. Guarda la transformación final de cada pieza en el espacio local de su padre. Anima aproximación, alineación y encaje por el eje físico. Muestra un detalle antes de ocultarlo. Mantén en pantalla las piezas fijadas. Reserva una vista final que explique el conjunto.
- Para temas abstractos define una correspondencia visual estable entre objetos y conceptos. Para producto prioriza la función propia del objeto y una silueta limpia. Evita repetir un giro idéntico en todos los planos.
- Planifica los cortes en fotogramas inclusivos desde 1. Descuenta los solapes en el montaje. Usa una duración neta por plano en el JSON. Sincroniza rótulos con la acción y deja tiempo de lectura.

## Construcción y acabado

Trabaja en una carpeta nueva o una versión del proyecto. Conserva las fuentes. Copia [estudio.py](assets/estudio.py) al proyecto si partes de cero. **Importarlo reinicia la escena en memoria.** Úsalo solo en un proceso independiente de bpy, nunca dentro de la sesión interactiva del usuario. Para editar un .blend existente abre una copia y adapta los auxiliares sin reiniciar Blender.

La plantilla aporta primitivas con biseles, materiales con capa de barniz y microtextura, cuatro luces y cámara de perspectiva. Está calibrada para un objeto de unas 6–7 unidades sobre X, Z vertical, cámara hacia +Y, frente hacia −Y. Ajusta la escala, cámara y luces al tema. Usa pivotes locales, curvas de velocidad suaves y movimiento secundario motivado. Evita intersecciones, rebotes de piezas rígidas al encajar y desenfoque excesivo en texto. Para FORMA combina fondos saturados, sombras suaves, grafito, metal, esmalte y un acento cálido. Compón títulos breves, numeración discreta y tipografía legible. Adapta la identidad a la marca del usuario.

Configura s.frame_end, s.render.fps, resolución y composición antes de guardar el .blend. El estudio inicia con transparencia, 54 fotogramas y una fuente de Windows que puedes sustituir. Agrega un fondo físico o compón el RGBA con sombras, color y gráficos antes de codificar. Empaqueta recursos externos. Conserva el script que genera las escenas.

## Ejecución

En estos ejemplos PROD representa la ruta absoluta de [production.py](scripts/production.py). En Windows usa Python con Pillow y FFmpeg/ffprobe en PATH. Para las dos órdenes de Blender utiliza un intérprete con bpy y Pillow. En el equipo de FORMA funcionó el prefijo `uv run --offline --python 3.11 --with bpy==4.3.0 --with "numpy<2" --with pillow python` si los paquetes ya están en caché.

```text
python PROD plan plan.json
python PROD sample plan.json --blend escena.blend
python PROD render plan.json --blend escena.blend
python PROD encode plan.json
python PROD verify plan.json --video video.mp4
```

- sample calcula principio, centro y fin de cada plano a calidad final. Usa --frames 1 30 60 para acotar la prueba. Revisa imágenes reales, legibilidad y extremos de movimiento. Calcula tiempo restante a partir de varias muestras y espacio libre. Elige motor, muestras y rebotes según ruido, reflejos, equipo y tiempo. Los 16 samples adaptativos y cinco rebotes de FORMA son un punto de partida.
- render reanuda desde frames/000001.png junto al plan. Reutiliza imágenes legibles de tamaño correcto, sin detectar cambios de escena. Si cambia el contenido, cámara, calidad o animación usa otra carpeta de versión. Para varios .blend prepara planes y directorios por toma, y verifica el montaje contra el plan global.
- encode admite una secuencia opaca y genera H.264 sin audio. Para posproducción personalizada guarda los fotogramas compuestos con un plan en otra carpeta o usa tu montaje y ejecuta verify sobre el MP4 terminado. No mezcles previas con originales.
- Inspecciona el inicio, final, cortes y movimiento del archivo exportado. Entrega video, vista previa y editables con sus dependencias. Indica duración real, resolución nativa, ajustes relevantes, audio y límites. Distingue claramente animática, prueba parcial y render final.
