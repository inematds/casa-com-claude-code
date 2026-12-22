# Home with Claude Code

[![Home with Claude Code](guia/assets/banner-en.jpg)](https://inematds.github.io/casa-com-claude-code/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Describe a household routine to Claude Code and review the file before bringing the idea into Home Assistant, the platform that coordinates your home devices. The kit shows you how to prepare an automation, a scene, and a dashboard in a separate copy. You can run the first check without turning on any devices.

[Guide and learning path](https://inematds.github.io/casa-com-claude-code/guia/en/) · [Build from scratch](PLAYBOOK.en.md) · [Workbench](bancada/)

All three views are available. The guide provides the learning path, the playbook covers implementation, and this repository contains the kit.

🎬 Video in production.

## Technical setup

Use Python 3 with PyYAML. The checker is free. The Claude Code examples were generated using an active subscription.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'PyYAML>=6,<7'
python conferir.py config/automacoes.yaml
```

## The process, start to finish

1. 🧠 Copy the project and keep a backup of the files before editing. Start with the instructions in [CLAUDE.md](CLAUDE.md).
2. 🤖 Read the [requests](bancada/PEDIDOS.md) and use your Claude Code subscription to draft YAML proposals. Use fictional entities at this stage.
3. ⚙️ Run `python3 conferir.py bancada/propostas.yaml`. When tested on this machine on December 22, 2026, five proposals passed. The checker rejected one proposal to unlock a fictional lock and returned exit code 1.
4. ⚙️ Run `python3 conferir.py config/automacoes.yaml`. All five example automations pass with exit code 0.
5. 🧠 In a test installation, make a backup, adjust the entity names, and merge in the example configuration. Ask the operator to run `homeassistant.check_config` and check each rule’s trace and behavior individually before using it at home. The examples have yet to be tested in a real home.

## What the checker covers

The checker reads a list in modern YAML format and allows only actions that turn lights and fans on or off using explicit IDs. It rejects indirect actions, dynamic targets, and domains outside the allowed list. A passing result leaves real entities, full compatibility, physical effects, and trigger logic unverified. Dashboards and scenes are outside the scope of the automatic checks. A relay incorrectly classified as a light still needs human review even if the proposal passes.

## Optional access via MCP

You can edit files without signing in to Home Assistant. The official MCP server was introduced in Home Assistant 2025.2. The documentation reviewed on December 22, 2026, describes a configurable primary URL and options that vary by version. To explore, start with a test instance, disable broad exposure, select only the tools and entities you need, and enable read-only access on the primary URL if available. Check the documentation for your installed version before authenticating. The kit’s workflow requires no tokens, MCP activation, or public internet access to the instance.

In the version documented at the time of review, open **Settings → System → AI**, enable the protocol, and copy the **Main URL**. Configure the exposed tools before connecting. In Claude Code, register the endpoint with `claude mcp add --transport http --scope local home-assistant '<Main URL>'` and use `/mcp` only when the instance advertises a compatible authentication method. The client needs network access to the address. If authentication is incompatible, use the file-only workflow. This connection was not tested.

- [Home Assistant MCP server](https://www.home-assistant.io/integrations/mcp_server/)
- [MCP in Claude Code](https://code.claude.com/docs/en/mcp)
- [YAML automations](https://www.home-assistant.io/docs/automation/yaml/)
- [Configuration check](https://www.home-assistant.io/actions/homeassistant.check_config/)

Run `python conferir.py novas-propostas.yaml` as well if you generated a proposal. The reusable sandbox includes [six everyday prompts](bancada/PEDIDOS.md) and the [scene and dashboard exercises in Portuguese](bancada/CENA-E-PAINEL.md) show what to compare and how to test in the interface.
