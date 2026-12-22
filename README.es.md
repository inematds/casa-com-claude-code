# Casa con Claude Code

[![Casa con Claude Code](guia/assets/banner-es.jpg)](https://inematds.github.io/casa-com-claude-code/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Describe una rutina de tu casa a Claude Code y revisa el archivo antes de llevar la idea a Home Assistant, la plataforma que coordina los dispositivos del hogar. El kit muestra cómo preparar una automatización, una escena y un panel en una copia separada. Puedes hacer la primera revisión sin encender ningún dispositivo.

[Guía y ruta de aprendizaje](https://inematds.github.io/casa-com-claude-code/guia/es/) · [Construir desde cero](PLAYBOOK.es.md) · [Banco de pruebas](bancada/)

Las tres perspectivas están disponibles: la ruta de aprendizaje en la guía, la implementación en el playbook y el kit en este repositorio.

🎬 Video: en producción.

## Instalación técnica

Usa Python 3 con PyYAML. El verificador es gratuito. Para generar los ejemplos con Claude Code se usó una suscripción activa.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'PyYAML>=6,<7'
python conferir.py config/automacoes.yaml
```

## El proceso, de principio a fin

1. 🧠 Copia el proyecto y guarda una copia de los archivos antes de editarlos. Empieza por las instrucciones de [CLAUDE.md](CLAUDE.md).
2. 🤖 Lee [las solicitudes](bancada/PEDIDOS.md) y prepara una propuesta en YAML con la suscripción de Claude Code. Usa entidades ficticias en esta etapa.
3. ⚙️ Ejecuta `python3 conferir.py bancada/propostas.yaml`. En la prueba del 22/12/2026 en este equipo, cinco propuestas pasaron y una propuesta para desbloquear una cerradura ficticia fue rechazada con el código 1.
4. ⚙️ Ejecuta `python3 conferir.py config/automacoes.yaml`. Las cinco automatizaciones de ejemplo pasan con el código 0.
5. 🧠 En una instalación de prueba, haz una copia de seguridad, ajusta los nombres de las entidades e integra los ejemplos de configuración. Pídele al operador que ejecute `homeassistant.check_config` y revise la traza y el comportamiento de cada regla por separado antes de usarla en casa. No se ha probado en una vivienda real.

## Alcance del verificador

El verificador lee una lista en el formato YAML moderno y limita las acciones a encender o apagar luces y ventiladores con identificadores explícitos. Rechaza las acciones indirectas, los objetivos dinámicos y los dominios ajenos a la lista. Un resultado positivo no valida las entidades reales, la compatibilidad completa, los efectos físicos ni la lógica de activación. El verificador no revisa automáticamente los paneles ni las escenas. Si un relé está clasificado por error como luz, requiere revisión humana aunque la propuesta pase.

## Consulta opcional mediante MCP

Puedes editar los archivos sin autenticarte en Home Assistant. El servidor MCP oficial se incorporó en Home Assistant 2025.2. La documentación consultada el 22/12/2026 describe una URL principal configurable y opciones que dependen de la versión. Para explorarlo, empieza con una instancia de prueba, desactiva la exposición general, selecciona únicamente las herramientas y entidades necesarias y habilita el modo de solo lectura en la URL principal si está disponible. Consulta la documentación de la versión instalada antes de autenticarte. El flujo del kit no crea tokens, no activa MCP ni requiere publicar la instancia en Internet.

En la versión de la documentación consultada, abre **Configuración → Sistema → IA**, habilita el protocolo y copia la **URL principal**. Configura las herramientas expuestas antes de conectar. En Claude Code, registra el punto de acceso con `claude mcp add --transport http --scope local home-assistant '<URL principal>'` y usa `/mcp` solo si la instancia anuncia un método de autenticación compatible. El cliente debe poder acceder a esa dirección. Si el inicio de sesión es incompatible, sigue con archivos locales. Esta conexión quedó sin probar.

- [Servidor MCP de Home Assistant](https://www.home-assistant.io/integrations/mcp_server/)
- [MCP en Claude Code](https://code.claude.com/docs/en/mcp)
- [Automatizaciones en YAML](https://www.home-assistant.io/docs/automation/yaml/)
- [Verificación de la configuración](https://www.home-assistant.io/actions/homeassistant.check_config/)

Ejecuta también `python conferir.py novas-propostas.yaml` si generaste una propuesta. El banco reutilizable incluye [seis pedidos cotidianos](bancada/PEDIDOS.md) y los [ejercicios de escena y panel en portugués](bancada/CENA-E-PAINEL.md) muestran qué comparar y cómo probar en la interfaz.
