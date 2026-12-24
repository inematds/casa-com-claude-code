# Casa con Claude Code

[![Casa con Claude Code](guia/assets/banner-es.jpg)](https://inematds.github.io/casa-com-claude-code/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Descríbele una rutina de tu casa a Claude Code y revisa el archivo antes de llevar la idea a Home Assistant, la plataforma que coordina los dispositivos de tu hogar. El kit muestra cómo preparar una automatización, una escena y un panel en una copia separada. Puedes hacer la primera revisión sin encender ningún dispositivo.

[Guía y ruta de aprendizaje](https://inematds.github.io/casa-com-claude-code/guia/es/) · [Construir desde cero](PLAYBOOK.es.md) · [Banco de pruebas](bancada/)

Las tres perspectivas están disponibles en la guía, el playbook y este repositorio, donde encontrarás la ruta de aprendizaje, la implementación y el kit, respectivamente.

🎬 Video en producción.

## Cuánto cuesta

La guía, el kit y el verificador son gratuitos. Para generar tus propias reglas, necesitas una suscripción activa de Claude Code; consulta el precio en el sitio oficial. El kit no usa API con cobro por uso. Para hacer pruebas con dispositivos, necesitas tener Home Assistant y los dispositivos.

- **🧠 IA:** Claude Code escribe las propuestas de automatización, escena y panel. Cada solicitud consume el límite de tu plan.
- **⚙️ Programa, sin IA:** El verificador en Python lee las automatizaciones en tu computadora y muestra qué pasó la revisión y qué quedó bloqueado. No consume IA.

## Qué incluye el kit

Este kit te ayuda a convertir una rutina de tu casa en una regla escrita y a hacer una primera revisión en tu computadora sin encender ningún dispositivo. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Verificador de automatizaciones](conferir.py)**: lee las reglas, muestra cuáles pasaron la verificación y explica por qué bloqueó las demás. Solo acepta acciones que enciendan o apaguen luces y ventiladores.
- **[Seis instrucciones listas para usar (en portugués)](bancada/PEDIDOS.md)**: le pide a Claude Code seis reglas del día a día con dispositivos ficticios, como apagar la luz de la sala a las 11 de la noche.
- **[Cinco automatizaciones de ejemplo](config/automacoes.yaml)**: muestra reglas listas para usar que controlan luces y ventiladores según la hora, el movimiento, la humedad o la temperatura, con dispositivos ficticios.
- **[Escena de ejemplo](config/cenas.yaml)**: muestra cómo escribir una escena que guarda la configuración que quieres para tus dispositivos, como dejar encendida la luz de la sala para leer.
- **[Panel de ejemplo](config/painel.yaml)**: muestra cómo armar un panel sencillo que reúne dos luces y la humedad del baño en una sola pantalla.
- **[Configuración que reúne todo](config/configuration.yaml)**: integra las automatizaciones, la escena y el panel de ejemplo para que puedas usarlos en una instalación de prueba de Home Assistant.
- **[Reglas para Claude Code (en portugués)](CLAUDE.md)**: indica a la IA que trabaje solo en la copia, haga una copia de seguridad, muestre los cambios y espere a que los revises.

**Qué más incluye**

- **[Ejercicios de escena y panel (en portugués)](bancada/CENA-E-PAINEL.md)**: incluye dos instrucciones para practicar, te indica qué comparar y enumera los pasos para llevar la idea a una instalación de prueba.
- **[Prueba con una regla no permitida](bancada/propostas.yaml)**: reúne seis propuestas generadas por la IA. Una desbloquea una cerradura ficticia y sirve para comprobar que el verificador la bloquee.
- **[Instrucción original de la prueba (en portugués)](bancada/PEDIDO-MEDIDO.md)**: guarda el texto que generó las seis propuestas de la prueba, incluida la que el verificador debe bloquear.
- **[Resultado de la prueba](bancada/resultado.txt)**: registra el resultado de la verificación. Cinco propuestas pasaron y el verificador bloqueó una. Puedes compararlo con tu resultado.
- **[Manual paso a paso](PLAYBOOK.es.md)**: explica cómo descargar el kit, preparar Python, generar propuestas y hacer la primera revisión.

## Instalación técnica

Usa Python 3 con PyYAML. Si quieres generar tus propias propuestas, instala y abre Claude Code siguiendo la [guía de Anthropic](https://code.claude.com/docs/en/quickstart). Abre una terminal en la carpeta que descargaste de GitHub. El verificador es gratuito. Para generar las propuestas con Claude Code se usó una suscripción activa.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'PyYAML>=6,<7'
python conferir.py config/automacoes.yaml
```

## El proceso, de principio a fin

1. 🧠 Copia el proyecto y guarda una copia de los archivos antes de editarlos. Empieza por las instrucciones de [CLAUDE.md](CLAUDE.md).
2. 🤖 Lee [las solicitudes](bancada/PEDIDOS.md) y genera `novas-propostas.yaml` con `claude -p --tools '' < bancada/PEDIDOS.md > novas-propostas.yaml`. Usa entidades inventadas.
3. ⚙️ Verifica el resultado con `python3 conferir.py novas-propostas.yaml`. Para compararlo con el resultado registrado, ejecuta por separado `python3 conferir.py bancada/propostas.yaml`. En la prueba del 22/12/2026 en este equipo, cinco propuestas pasaron. El verificador rechazó una propuesta para desbloquear una cerradura ficticia y devolvió el código 1.
4. ⚙️ Ejecuta `python3 conferir.py config/automacoes.yaml`. Las cinco automatizaciones de ejemplo pasan la verificación con el código 0.
5. 🧠 En una instalación de prueba, sigue [los pasos para hacer una copia de seguridad, editar y validar](bancada/CENA-E-PAINEL.md). Una entidad es el nombre que la plataforma le da a un dispositivo o estado, como la luz de la sala. Una traza muestra los pasos que siguió un intento de ejecutar la regla. La prueba en una casa real sigue pendiente.

## Alcance del verificador

El verificador lee una lista en el formato YAML moderno y limita las acciones a encender o apagar luces y ventiladores con identificadores explícitos. Rechaza acciones indirectas, destinos dinámicos y dominios fuera de la lista. Las entidades reales, la compatibilidad completa, los efectos físicos y la lógica de activación quedan fuera de esta verificación. Los paneles y las escenas requieren una revisión aparte. Un relé clasificado por error como luz requiere una revisión humana incluso si la propuesta pasa la verificación.

## Consulta opcional mediante MCP

Puedes editar los archivos sin autenticarte en Home Assistant. El servidor MCP oficial se introdujo en Home Assistant 2025.2. La documentación consultada el 22/12/2026 describe una URL principal configurable y opciones que dependen de la versión. Para explorarlo, empieza con una instancia de prueba, desactiva la exposición general, selecciona solo las herramientas y entidades necesarias y habilita el modo de solo lectura en la URL principal si está disponible. Consulta la documentación de la versión instalada antes de autenticarte. Puedes usar el kit sin crear tokens, habilitar MCP ni publicar la instancia en internet.

En la versión de la documentación consultada, abre **Configuración → Sistema → IA**, activa el protocolo y copia la **URL principal**. Configura las herramientas antes de conectarte. En una sesión de Claude Code, registra el punto de conexión con `claude mcp add --transport http --scope local home-assistant '<URL principal>'` y usa `/mcp` solo si el método de autenticación que anuncia la instancia es compatible. El cliente debe poder acceder a la URL. Si el inicio de sesión es incompatible, sigue trabajando con los archivos. La prueba de esta conexión sigue pendiente.

- [Servidor MCP de Home Assistant](https://www.home-assistant.io/integrations/mcp_server/)
- [MCP en Claude Code](https://code.claude.com/docs/en/mcp)
- [Automatizaciones en YAML](https://www.home-assistant.io/docs/automation/yaml/)
- [Verificación de la configuración](https://www.home-assistant.io/actions/homeassistant.check_config/)

Si generaste una propuesta, verifícala también con `python conferir.py novas-propostas.yaml`. El banco de pruebas reutilizable incluye [seis solicitudes cotidianas](bancada/PEDIDOS.md). [Los ejercicios de escena y panel](bancada/CENA-E-PAINEL.md) muestran qué comparar y cómo hacer las pruebas en la interfaz.