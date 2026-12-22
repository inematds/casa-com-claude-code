"""Verifica o subconjunto de automações YAML usado no kit."""
import argparse
from datetime import time
import math
import re
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:
    yaml = None

ALVOS = {"light": {"turn_on", "turn_off"}, "fan": {"turn_on", "turn_off"}}
SENSIVEL = re.compile(r"gas|gás|fechadura|alarme", re.IGNORECASE)
DIAS = {"mon", "tue", "wed", "thu", "fri", "sat", "sun"}
ENTIDADE = re.compile(r"[a-z_]+\.[a-z0-9_]+")


def entidade(value):
    return isinstance(value, str) and ENTIDADE.fullmatch(value) is not None


def gatilho_valido(step):
    tipo = step["trigger"]
    if tipo == "time":
        try:
            time.fromisoformat(step.get("at", ""))
        except (TypeError, ValueError):
            return False
        return True
    if tipo == "state":
        return entidade(step.get("entity_id")) and any(
            isinstance(step.get(key), str) and step[key] for key in ("from", "to")
        )
    if tipo == "numeric_state":
        limits = [step[key] for key in ("above", "below") if key in step]
        return entidade(step.get("entity_id")) and bool(limits) and all(
            type(limit) in (int, float) and math.isfinite(limit) for limit in limits
        )
    return False


def condicao_valida(step):
    if not isinstance(step, dict):
        return False
    if step.get("condition") == "time":
        days = step.get("weekday")
        return (set(step) == {"condition", "weekday"} and isinstance(days, list)
                and bool(days) and all(isinstance(day, str) and day in DIAS for day in days))
    return (step.get("condition") == "state" and entidade(step.get("entity_id"))
            and isinstance(step.get("state"), str) and bool(step["state"]))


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
    if not all(gatilho_valido(step) for step in item["triggers"]):
        return "gatilho incompleto ou fora do subconjunto: horário, estado ou limiar numérico"
    conditions = item.get("conditions", [])
    if not isinstance(conditions, list) or not all(condicao_valida(step) for step in conditions):
        return "condição incompleta ou fora do subconjunto de condições por estado ou dia da semana"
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
    if yaml is None:
        parser.exit(2, "PyYAML indisponível neste Python. Use o ambiente descrito no README.\n")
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
