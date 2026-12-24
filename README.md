# Motion Graphics 3D · FORMA

Skill en español para convertir una idea en un video 3D editable. El agente prepara el guion y los modelos, anima las piezas en Blender, comprueba el encuadre y exporta un MP4. Incluye un estudio de iluminación, materiales, una plantilla de cámara y un ejemplo de planificación para montar una PC en 40 segundos.

## Uso con Codex o Antigravity

Clona este repositorio y abre su carpeta raíz como proyecto. La skill sigue la estructura de [Codex](https://developers.openai.com/codex/skills/) y [Antigravity](https://antigravity.google/docs/skills/). Para añadirla a otro proyecto copia la carpeta completa [.agents/skills/motion-graphics-3d](.agents/skills/motion-graphics-3d) a la ruta equivalente. Inicia una nueva sesión.

```text
Usa $motion-graphics-3d para explicar en 15 segundos cómo funciona una cámara.
Quiero un corte transversal del objetivo, rótulos en español y el proyecto editable.
```

El agente necesita acceso local a la carpeta de trabajo y a un entorno de ejecución. El ejemplo de PC es un plan JSON. Cada video requiere construir sus propios modelos y movimientos.

## Entorno reproducible

- Python 3.11, bpy 4.3.0, NumPy anterior a 2 y Pillow para la escena. FFmpeg y ffprobe en PATH para exportar.
- Opcionalmente usa uv para aislar las dependencias. Si deseas una fuente específica, define FORMA_FONT con la ruta de un archivo local autorizado. En ausencia de Arial Bold se utiliza la tipografía integrada de Blender.
- Importa estudio.py únicamente en un proceso de Blender independiente. Inicializa una escena vacía y descarta la sesión en memoria.

Para revisar el ejemplo desde la raíz, sin ejecutar Blender, usa

```sh
python .agents/skills/motion-graphics-3d/scripts/production.py plan .agents/skills/motion-graphics-3d/references/pc.json
```

El resultado esperado son nueve planos y 1200 fotogramas a 30 fps. El [flujo completo](.agents/skills/motion-graphics-3d/SKILL.md) describe cómo muestrear, reanudar, codificar y verificar. Al cambiar geometría, materiales o cámara abre una carpeta de versión nueva para evitar reutilizar fotogramas antiguos.

## Licencia

[MIT](LICENSE). Los programas y recursos de terceros conservan sus propias licencias.
