# Arma un banco de pruebas para automatizaciones del hogar

Escribes la rutina en portugués, obtienes una propuesta y la sometes a una revisión estática local. Usa Python 3 y PyYAML 6. La verificación local es gratuita y se midió en este equipo el 22/12/2026. La generación de propuestas requiere una suscripción activa a Claude Code. La etapa en el hogar depende de una instalación de prueba.

```text
Solicitud en portugués → propuesta en YAML → revisión estática local → revisión humana
```

- `CLAUDE.md` orienta al agente y exige una copia de seguridad y una revisión.
- `conferir.py` lee un archivo de automatizaciones e imprime el resultado de cada propuesta.
- `config/configuration.yaml` conecta los ejemplos de automatización, escena y panel.
- `config/automacoes.yaml`, `config/cenas.yaml` y `config/painel.yaml` contienen los ejemplos.
- `bancada/` guarda las solicitudes, la salida original y el resultado observado.

## El proceso, de principio a fin

1. 🧠 Crea una copia. Ejecuta `git clone https://github.com/inematds/casa-com-claude-code.git` y `cd casa-com-claude-code`. Si prefieres, descarga el ZIP desde el botón Code de GitHub y abre la terminal en la carpeta que extrajiste. Verifica con `ls config` → cuatro archivos YAML.
2. ⚙️ Prepara Python. Ejecuta `python3 -m venv .venv`, `. .venv/bin/activate` y `python -m pip install 'PyYAML>=6,<7'`. Verifica con `python -c 'import yaml; print(yaml.__version__)'` → versión 6.
3. 🤖 Si quieres generar propuestas, instala [Claude Code](https://code.claude.com/docs/en/quickstart), ábrelo en la carpeta e inicia sesión con tu suscripción. Para el ejercicio, ejecuta `claude -p --tools '' < bancada/PEDIDOS.md > novas-propostas.yaml` con tu suscripción y sin claves de API en el entorno. Si la respuesta viene en un bloque de código Markdown, conserva solo el contenido YAML. Verifica que el archivo contenga seis elementos con alias y acciones. La solicitud original que se usó para la medición está en `bancada/PEDIDO-MEDIDO.md`.
4. ⚙️ Si generaste nuevas propuestas, ejecuta `python conferir.py novas-propostas.yaml` → un resultado por elemento, código 0 si todos pasan o 1 si alguno se bloquea. Para repetir la medición, ejecuta `python conferir.py bancada/propostas.yaml` → cinco propuestas pasaron, una se bloqueó, código 1. Ejecuta `python conferir.py config/automacoes.yaml` → cinco pasaron, ninguna se bloqueó, código 0.
5. 🧠 Sigue [los pasos de copia de seguridad, edición y validación](bancada/CENA-E-PAINEL.md) en una instalación de prueba de Home Assistant. En el editor de automatizaciones, el ID es el nombre que identifica a cada dispositivo. La traza es el registro de los pasos ejecutados. La verificación de la configuración debe terminar sin errores antes de habilitar la regla de prueba. Quedó pendiente la prueba en la instalación del hogar.

La revisión estática se ejecuta bajo demanda y muestra los resultados en la terminal. En la instalación de prueba de Home Assistant, pausa la automatización desde el editor si el comportamiento es inesperado. Lee la traza antes de hacer ajustes. Si la revisión bloquea una acción fuera del alcance, déjala fuera de la configuración y revísala manualmente.

Si generaste una propuesta, verifícala también con `python conferir.py novas-propostas.yaml`. El banco de pruebas reutilizable incluye [seis solicitudes cotidianas](bancada/PEDIDOS.md). [Los ejercicios de escena y panel](bancada/CENA-E-PAINEL.md) muestran qué comparar y cómo hacer las pruebas en la interfaz.