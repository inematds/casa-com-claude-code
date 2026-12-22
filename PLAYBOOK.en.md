# Build a home automation test bench

Write a routine in Portuguese, get a proposal, and run a local static check. Use Python 3 and PyYAML 6. The local check is free and was benchmarked on this machine on December 22, 2026. Generating proposals requires an active Claude Code subscription. Trying the automations at home requires a test installation.

```text
Request in Portuguese → YAML proposal → local check → human review
```

- `CLAUDE.md` guides the agent and requires a backup and review.
- `conferir.py` reads an automation file and prints the result for each proposal.
- `config/configuration.yaml` includes the sample automations, scenes, and dashboard.
- `config/automacoes.yaml`, `config/cenas.yaml`, and `config/painel.yaml` contain the examples.
- `bancada/` stores the requests, the saved output, and the observed results.

## The process, start to finish

1. 🧠 Make a copy. Use the public files or copy `conferir.py`, `CLAUDE.md`, `config/`, and `bancada/` from your copy into an empty folder. Run `ls config` to confirm there are four YAML files.
2. ⚙️ Set up Python. Run `python3 -m venv .venv`, `. .venv/bin/activate`, and `python -m pip install 'PyYAML>=6,<7'`. Run `python -c 'import yaml; print(yaml.__version__)'` to confirm PyYAML is on version 6.
3. 🤖 Optionally, generate proposals with `claude -p --tools '' < bancada/PEDIDO-MEDIDO.md > novas-propostas.yaml` using your subscription, with no API keys set in the environment. If the response contains Markdown code fences, keep only the YAML document. To reproduce the recorded check, use the saved file.
4. ⚙️ Run `python conferir.py bancada/propostas.yaml`. Five passed, one was blocked, and the exit code was 1. Run `python conferir.py config/automacoes.yaml`. Five passed, none were blocked, and the exit code was 0.
5. 🧠 Back up the test instance before copying any changes. Merge the files without overwriting the existing configuration. Validate with `homeassistant.check_config`, review the entities, and check one trace per automation. No test was run on a home installation.

The check runs on demand and prints its results in the terminal. If an automation behaves unexpectedly in your Home Assistant test instance, pause it in the editor. Read the trace before making changes. If the check blocks an out-of-scope action, leave it out of the configuration and review it manually.

Run `python conferir.py novas-propostas.yaml` as well if you generated a proposal. The reusable sandbox includes [six everyday prompts](bancada/PEDIDOS.md) and the [scene and dashboard exercises in Portuguese](bancada/CENA-E-PAINEL.md) show what to compare and how to test in the interface.
