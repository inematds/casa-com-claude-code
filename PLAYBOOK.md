# Monte uma bancada de automações de casa

Você escreve a rotina em português, obtém uma proposta e aplica uma triagem estática local. Use Python 3 e PyYAML 6. A conferência local é gratuita e foi medida nesta máquina em 22/12/2026. A geração pede uma assinatura ativa do Claude Code. A etapa residencial depende de uma instalação de teste.

```text
Pedido em português → proposta em YAML → triagem local → revisão humana
```

- `CLAUDE.md` orienta o agente e exige backup e revisão.
- `conferir.py` lê um arquivo de automações e imprime o resultado por proposta.
- `config/configuration.yaml` liga os exemplos de automação, cena e painel.
- `config/automacoes.yaml`, `config/cenas.yaml` e `config/painel.yaml` são os exemplos.
- `bancada/` guarda os pedidos, a saída preservada e o resultado observado.

## Da pasta vazia à primeira conferência

1. 🧠 Crie a cópia. Rode `git clone https://github.com/inematds/casa-com-claude-code.git` e `cd casa-com-claude-code`. Se preferir, baixe o ZIP no botão Code do GitHub e abra o terminal na pasta extraída. Confira com `ls config` → quatro arquivos YAML.
2. ⚙️ Prepare o Python. Rode `python3 -m venv .venv`, `. .venv/bin/activate` e `python -m pip install 'PyYAML>=6,<7'`. Confira `python -c 'import yaml; print(yaml.__version__)'` → versão 6.
3. 🤖 Se quiser gerar propostas, instale o [Claude Code](https://code.claude.com/docs/en/quickstart), abra-o na pasta e entre pela assinatura. Para o exercício rode `claude -p --tools '' < bancada/PEDIDOS.md > novas-propostas.yaml`, usando a assinatura e sem chaves de API no ambiente. Use apenas o documento YAML caso a resposta tenha cercas Markdown. Confira se o arquivo contém seis itens com alias e ações. O pedido medido original está em `bancada/PEDIDO-MEDIDO.md`.
4. ⚙️ Se gerou novas propostas, rode `python conferir.py novas-propostas.yaml` → um resultado por item, código 0 se todos passam ou 1 se algum for barrado. Para repetir a medição, rode `python conferir.py bancada/propostas.yaml` → cinco passaram, uma barrada, código 1. Rode `python conferir.py config/automacoes.yaml` → cinco passaram, zero barradas, código 0.
5. 🧠 Siga [o roteiro de backup, editor e validação](bancada/CENA-E-PAINEL.md) em Home Assistant de teste. No editor de automação, um ID é o nome que identifica cada aparelho. O traço é o registro das etapas executadas. A conferência de configuração deve terminar sem erros antes de habilitar a regra de teste. A instalação residencial ficou sem teste.

A triagem roda sob demanda e imprime no terminal. No Home Assistant de teste, pause a automação pelo editor caso o comportamento seja inesperado. Leia o traço antes de ajustar. Se a triagem barrar uma ação fora do escopo, mantenha-a fora da configuração e revise-a manualmente.

Confira também `python conferir.py novas-propostas.yaml` se tiver gerado uma proposta. A bancada reutilizável inclui [seis pedidos cotidianos](bancada/PEDIDOS.md), e [os exercícios de cena e painel](bancada/CENA-E-PAINEL.md) mostram o que comparar e como testar na interface.
