# Monta un banco de pruebas para automatizaciones del hogar

Escribe la rutina en portugués, obtén una propuesta y sométela a una revisión estática local. Usa Python 3 y PyYAML 6. La verificación local es gratuita y se midió en este equipo el 22/12/2026. Para generar propuestas necesitas una suscripción activa a Claude Code. La etapa en el hogar requiere una instalación de prueba.

```text
Solicitud en portugués → propuesta en YAML → revisión local → revisión humana
```

- `CLAUDE.md` orienta al agente y exige una copia de seguridad y una revisión.
- `conferir.py` lee un archivo de automatizaciones e imprime el resultado de cada propuesta.
- `config/configuration.yaml` enlaza los ejemplos de automatización, escena y panel.
- `config/automacoes.yaml`, `config/cenas.yaml` y `config/painel.yaml` contienen los ejemplos.
- `bancada/` guarda las solicitudes, la salida original y el resultado observado.

## El proceso, de principio a fin

1. 🧠 Crea una copia. Usa los archivos públicos o copia `conferir.py`, `CLAUDE.md`, `config/` y `bancada/` de tu copia a una carpeta vacía. Comprueba con `ls config` → cuatro archivos YAML.
2. ⚙️ Prepara Python. Ejecuta `python3 -m venv .venv`, `. .venv/bin/activate` y `python -m pip install 'PyYAML>=6,<7'`. Comprueba con `python -c 'import yaml; print(yaml.__version__)'` → versión 6.
3. 🤖 Si quieres generar propuestas, ejecuta `claude -p --tools '' < bancada/PEDIDO-MEDIDO.md > novas-propostas.yaml` con tu suscripción y sin claves de API en el entorno. Si la respuesta viene dentro de un bloque de código Markdown, usa solo el documento YAML. Para repetir exactamente la verificación que se midió, usa el archivo original guardado.
4. ⚙️ Ejecuta `python conferir.py bancada/propostas.yaml` → cinco aprobadas, una bloqueada, código de salida 1. Ejecuta `python conferir.py config/automacoes.yaml` → cinco aprobadas, ninguna bloqueada, código de salida 0.
5. 🧠 Haz una copia de seguridad de la instancia de prueba antes de copiar los cambios. Integra los archivos sin reemplazar la configuración existente. Valida con `homeassistant.check_config`, revisa las entidades y verifica una traza por automatización. La instalación en el hogar quedó pendiente de prueba.

La revisión local se ejecuta bajo demanda e imprime los resultados en la terminal. En la instancia de prueba de Home Assistant, pausa la automatización desde el editor si se comporta de forma inesperada. Lee la traza antes de hacer ajustes. Si la revisión bloquea una acción fuera del alcance previsto, mantenla fuera de la configuración y revísala manualmente.

Ejecuta también `python conferir.py novas-propostas.yaml` si generaste una propuesta. El banco reutilizable incluye [seis pedidos cotidianos](bancada/PEDIDOS.md) y los [ejercicios de escena y panel en portugués](bancada/CENA-E-PAINEL.md) muestran qué comparar y cómo probar en la interfaz.
