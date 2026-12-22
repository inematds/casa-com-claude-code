"""Verifica o subconjunto de automações YAML usado no kit."""
import argparse
import re
from pathlib import Path

import yaml

ALVOS = {"light": {"turn_on", "turn_off"}, "fan": {"turn_on", "turn_off"}}
SENSIVEL = re.compile(r"gas|gás|fechadura|alarme", re.IGNORECASE)
ENTIDADE = re.compile(r"[a-z_]+\.[a-z0-9_]+")


def verificar(item):
    if not isinstance(item, dict):
        return "esperava um mapa"
    if any(not isinstance(item.get(key), str) or not item[key].strip()
           for key in ("id", "alias")):
        return "preencha id e alias"
    for key in ("triggers", "actions"):
        steps = item.get(key)
        singular = key[:-1]
        if not isinstance(steps, list) or not steps or any(
            not isinstance(step, dict) or not isinstance(step.get(singular), str)
            or not step[singular].strip() for step in steps
        ):
            return f"preencha {key} com a chave {singular}"
    if not isinstance(item.get("conditions", []), list) or any(
        not isinstance(condition, dict) for condition in item.get("conditions", [])
    ):
        return "conditions deve ser uma lista de mapas"
    for step in item["actions"]:
        domain, _, action = step["action"].partition(".")
        if action not in ALVOS.get(domain, set()) or set(step) != {"action", "target"}:
            return "ação fora do escopo. Revise e confirme manualmente"
        target = step["target"]
        if not isinstance(target, dict) or target.keys() != {"entity_id"}:
            return "informe apenas entity_id no alvo"
        entities = target["entity_id"]
        entities = [entities] if isinstance(entities, str) else entities
        if not isinstance(entities, list) or not entities or any(
            not isinstance(entity, str) or not ENTIDADE.fullmatch(entity)
            or not entity.startswith(f"{domain}.") or SENSIVEL.search(entity)
            for entity in entities
        ):
            return "alvo fora do escopo. Revise e confirme manualmente"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", type=Path)
    args = parser.parse_args()
    try:
        items = yaml.safe_load(args.arquivo.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError) as error:
        parser.exit(2, f"Falha de leitura ou sintaxe YAML: {error}\n")
    if not isinstance(items, list) or not items:
        parser.exit(2, "A raiz deve ser uma lista de automações com pelo menos um item.\n")
    passed = 0
    seen = set()
    for index, item in enumerate(items, 1):
        error = verificar(item)
        if error is None:
            if item["id"] in seen:
                error = "id duplicado"
            seen.add(item["id"])
        passed += error is None
        print(f"{index}: {'PASSOU' if error is None else 'BARROU — ' + error}")
    print(f"{passed} passaram, {len(items) - passed} barradas")
    return int(passed != len(items))


if __name__ == "__main__":
    raise SystemExit(main())
