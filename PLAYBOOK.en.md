# Build a home automation workbench

Write a routine in Portuguese, generate a proposal, and run a local static check. Use Python 3 and PyYAML 6. The local check is free and was benchmarked on this machine on December 22, 2026. Generating proposals requires an active Claude Code subscription. Testing the automations requires a test installation of Home Assistant.

```text
Request in Portuguese → YAML proposal → local check → human review
```

- `CLAUDE.md` guides the agent and requires a backup and review.
- `conferir.py` reads an automation file and prints a result for each proposal.
- `config/configuration.yaml` loads the automation, scene, and dashboard examples.
- `config/automacoes.yaml`, `config/cenas.yaml`, and `config/painel.yaml` contain the examples.
- `bancada/` holds the requests, the saved output, and the observed results.

## The process, start to finish

1. 🧠 Get a local copy. Run `git clone https://github.com/inematds/casa-com-claude-code.git` and `cd casa-com-claude-code`. You can also download the ZIP from GitHub’s Code button and open a terminal in the extracted folder. Run `ls config` to confirm that it lists four YAML files.
2. ⚙️ Set up Python. Run `python3 -m venv .venv`, `. .venv/bin/activate`, and `python -m pip install 'PyYAML>=6,<7'`. Run `python -c 'import yaml; print(yaml.__version__)'` to confirm that the version is 6.x.
3. 🤖 To generate proposals, install [Claude Code](https://code.claude.com/docs/en/quickstart), open it in the project folder, and sign in with your subscription. For the exercise, run `claude -p --tools '' < bancada/PEDIDOS.md > novas-propostas.yaml` using your subscription with no API keys in the environment. If the response contains Markdown code fences, keep only the YAML document. Confirm that the file contains six items, each with an alias and actions. The original request used for the benchmark is in `bancada/PEDIDO-MEDIDO.md`.
4. ⚙️ If you generated new proposals, run `python conferir.py novas-propostas.yaml`. It prints one result per item and exits with code 0 if all items pass or 1 if any are blocked. To reproduce the benchmark, run `python conferir.py bancada/propostas.yaml`. Five items passed and one was blocked, with exit code 1. Run `python conferir.py config/automacoes.yaml`. Five items passed and none were blocked, with exit code 0.
5. 🧠 Follow the [backup, editing, and validation walkthrough](bancada/CENA-E-PAINEL.md) in a Home Assistant test installation. In the automation editor, an ID is the name that identifies each device. The trace records the steps that ran. The configuration check must finish without errors before you enable the test automation. The home installation was left untested.

The check runs on demand and prints its results in the terminal. If an automation behaves unexpectedly in your Home Assistant test installation, disable it in the editor. Read the trace before making adjustments. If the check blocks an out-of-scope action, keep it out of the configuration and review it manually.

If you generated a proposal, also check it with `python conferir.py novas-propostas.yaml`. The reusable workbench includes [six everyday requests](bancada/PEDIDOS.md). The [scene and dashboard exercises](bancada/CENA-E-PAINEL.md) show what to compare and how to test in the interface.