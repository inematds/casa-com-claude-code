# Home with Claude Code

[![Home with Claude Code](guia/assets/banner-en.jpg)](https://inematds.github.io/casa-com-claude-code/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Describe a household routine to Claude Code and check the file before bringing the idea into Home Assistant, the platform that coordinates your home devices. The kit shows you how to prepare an automation, a scene, and a dashboard in a separate copy. You can run the first check without turning on any devices.

[Guide and learning path](https://inematds.github.io/casa-com-claude-code/guia/en/) · [Build from scratch](PLAYBOOK.en.md) · [Workbench](bancada/)

The guide provides the learning path, the playbook covers implementation, and this repository contains the kit.

🎬 Video in production.

## Setup

Use Python 3 with PyYAML. To generate your own proposals, follow the [Anthropic quickstart](https://code.claude.com/docs/en/quickstart) to install and launch Claude Code. Open a terminal in the folder you downloaded from GitHub. The checker is free. The proposals were generated with an active Claude Code subscription.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'PyYAML>=6,<7'
python conferir.py config/automacoes.yaml
```

## The process, start to finish

1. 🧠 Copy the project and back up the files before editing. Start with the instructions in [CLAUDE.md](CLAUDE.md).
2. 🤖 Read [the prompts](bancada/PEDIDOS.md) and generate `novas-propostas.yaml` with `claude -p --tools '' < bancada/PEDIDOS.md > novas-propostas.yaml`. Use fictional entities.
3. ⚙️ Check your output with `python3 conferir.py novas-propostas.yaml`. To compare it with the recorded results, run `python3 conferir.py bancada/propostas.yaml` separately. In a run on this machine on December 22, 2026, five proposals passed. The checker rejected one proposal to unlock a fictional lock and returned exit code 1.
4. ⚙️ Run `python3 conferir.py config/automacoes.yaml`. All five example automations pass with exit code 0.
5. 🧠 On a test installation, follow [the walkthrough for backup, editing, and validation](bancada/CENA-E-PAINEL.md). An entity is the name the platform gives a device or state, such as the living room light. A trace shows the steps an automation went through during a run. These steps have yet to be tested in a real home.

## What the checker covers

The checker reads a list in modern YAML format and allows only actions that turn lights and fans on or off using explicit IDs. It rejects indirect actions, dynamic targets, and domains outside the allowed list. A passing result leaves real entities, full compatibility, physical effects, and trigger logic unverified. Dashboards and scenes require separate checks. A relay incorrectly classified as a light still needs human review even if the proposal passes.

## Optional MCP access

You can edit the files without signing in to Home Assistant. Home Assistant introduced its official MCP server in version 2025.2. The documentation reviewed on December 22, 2026 describes a configurable primary URL and options that vary by version. To explore, start with a test instance, disable broad exposure, select only the tools and entities you need, and enable read-only access on the primary URL if available. Check the documentation for your installed version before signing in. The kit’s workflow runs without creating tokens, enabling MCP, or exposing the instance to the internet.

In the version covered by the documentation, open **Settings → System → AI**, enable the protocol, and copy the **Primary URL**. Configure the tools before connecting. In a Claude Code session, register the endpoint with `claude mcp add --transport http --scope local home-assistant '<URL principal>'` and use `/mcp` only if Claude Code supports the authentication method advertised by the instance. The client must be able to reach the URL. If the authentication method is incompatible, keep using the file-based workflow. This connection has yet to be tested.

- [Home Assistant MCP server](https://www.home-assistant.io/integrations/mcp_server/)
- [MCP in Claude Code](https://code.claude.com/docs/en/mcp)
- [YAML automations](https://www.home-assistant.io/docs/automation/yaml/)
- [Configuration check](https://www.home-assistant.io/actions/homeassistant.check_config/)

If you generated a proposal, also run `python conferir.py novas-propostas.yaml`. The reusable workbench includes [six everyday prompts](bancada/PEDIDOS.md). The [scene and dashboard exercises](bancada/CENA-E-PAINEL.md) show what to compare and how to test it in the interface.