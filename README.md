# Casa com Claude Code

[![Casa com Claude Code](guia/assets/banner.jpg)](https://inematds.github.io/casa-com-claude-code/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Descreva uma rotina da casa ao Claude Code e confira o arquivo antes de levar a ideia ao Home Assistant, a plataforma que coordena os dispositivos da casa. O kit mostra como preparar uma automação, uma cena e um painel em uma cópia separada. Você consegue fazer a primeira conferência sem ligar nenhum aparelho.

[Guia e trilha](https://inematds.github.io/casa-com-claude-code/guia/) · [Construir do zero](PLAYBOOK.md) · [Bancada](bancada/)

As três visões estão disponíveis: trilha no guia, implementação no playbook e kit neste repositório.

🎬 Vídeo: em produção.

## Quanto custa

O guia, o kit e o conferidor são gratuitos. Para gerar suas próprias regras, você precisa de uma assinatura ativa do Claude Code; confira o preço no site oficial. O kit não usa API com cobrança por uso. Para testar com aparelhos, você precisa ter o Home Assistant e os dispositivos.

- **🧠 IA:** O Claude Code escreve as propostas de automação, cena e painel. Cada pedido gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O conferidor em Python lê as automações no seu computador e mostra o que passou ou foi barrado. Não gasta IA.

## O que vem no kit

Este kit serve para transformar uma rotina da casa em regra escrita e fazer uma primeira conferência no computador, sem ligar nenhum aparelho. Para isso, você recebe:

**As peças principais**

- **[Conferidor de automações](conferir.py)**: lê as regras e mostra quais passaram e quais barrou, com o motivo; só aceita ligar ou desligar luz e ventilador.
- **[Seis pedidos prontos](bancada/PEDIDOS.md)**: pede ao Claude Code seis regras do dia a dia, como apagar a luz da sala às 23h, com aparelhos inventados.
- **[Cinco automações de exemplo](config/automacoes.yaml)**: mostra regras prontas de luz e ventilador por horário, movimento, umidade e temperatura, com aparelhos inventados.
- **[Cena de exemplo](config/cenas.yaml)**: mostra como escrever uma cena, que é o estado desejado dos aparelhos: aqui, a luz da sala ligada para leitura.
- **[Painel de exemplo](config/painel.yaml)**: mostra como montar uma tela simples com duas luzes e a umidade do banheiro.
- **[Configuração que junta tudo](config/configuration.yaml)**: liga as automações, a cena e o painel de exemplo para uso em um Home Assistant de teste.
- **[Regras para o Claude Code](CLAUDE.md)**: orienta a IA a trabalhar só na cópia, fazer backup, mostrar o que mudou e esperar a sua revisão.

**O que vem junto**

- **[Exercícios de cena e painel](bancada/CENA-E-PAINEL.md)**: traz dois pedidos para treinar, diz o que comparar e lista os passos para levar a ideia a uma instalação de teste.
- **[Teste com uma regra proibida](bancada/propostas.yaml)**: reúne seis propostas geradas pela IA; uma destranca uma fechadura inventada e serve para ver o conferidor barrar.
- **[Pedido original do teste](bancada/PEDIDO-MEDIDO.md)**: guarda o texto que gerou as seis propostas do teste, incluindo a que deve ser barrada.
- **[Resultado do teste](bancada/resultado.txt)**: registra o que o conferidor respondeu: cinco propostas passaram e uma foi barrada. Dá para comparar com o seu.
- **[Manual passo a passo](PLAYBOOK.md)**: explica como baixar o kit, preparar o Python, gerar propostas e fazer a primeira conferência.

## Instalação técnica

Use Python 3 com PyYAML. Se quiser gerar suas propostas, instale e abra o Claude Code pelo [guia da Anthropic](https://code.claude.com/docs/en/quickstart). Abra um terminal na pasta que recebeu do GitHub. O conferidor é gratuito. A geração com Claude Code usou assinatura ativa.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'PyYAML>=6,<7'
python conferir.py config/automacoes.yaml
```

## O processo, do início ao fim

1. 🧠 Copie o projeto e reserve uma cópia dos arquivos antes de editar. Comece pelas instruções em [CLAUDE.md](CLAUDE.md).
2. 🤖 Leia [os pedidos](bancada/PEDIDOS.md) e gere `novas-propostas.yaml` com `claude -p --tools '' < bancada/PEDIDOS.md > novas-propostas.yaml`. Use entidades inventadas.
3. ⚙️ Confira sua saída com `python3 conferir.py novas-propostas.yaml`. Para comparar com a medição preservada, rode separadamente `python3 conferir.py bancada/propostas.yaml`. Medido em 22/12/2026 nesta máquina: cinco passaram, uma proposta de destrancar fechadura fictícia foi barrada, com código 1.
4. ⚙️ Rode `python3 conferir.py config/automacoes.yaml`. As cinco automações de exemplo passam com código 0.
5. 🧠 Em uma instalação de teste, siga [o roteiro de backup, editor e validação](bancada/CENA-E-PAINEL.md). Uma entidade é o nome que a plataforma dá a um aparelho ou estado, como a luz da sala. Um traço mostra as etapas que uma tentativa da regra percorreu. Não testado em casa real.

## Escopo do conferidor

O conferidor lê uma lista com formato YAML moderno e limita as ações a ligar ou desligar luzes e ventiladores com IDs explícitos. Ele rejeita ações indiretas, alvos dinâmicos e domínios fora da lista. Um resultado positivo não valida entidades reais, compatibilidade integral, efeitos físicos ou lógica de disparo. Ele não confere automaticamente painéis e cenas. Um relé classificado incorretamente como luz precisa de revisão humana mesmo quando a proposta passa.

## Consulta opcional via MCP

A edição em arquivos funciona sem autenticar no Home Assistant. O servidor MCP oficial foi introduzido no Home Assistant 2025.2. A documentação consultada em 22/12/2026 descreve uma URL principal configurável e opções que dependem da versão. Para explorar, comece por uma instância de teste, desative a exposição geral, selecione somente as ferramentas e entidades necessárias e habilite somente leitura na URL principal se disponível. Consulte a documentação da versão instalada antes de autenticar. O fluxo do kit não cria tokens, não liga o MCP e não exige publicar a instância na internet.

Na versão da documentação consultada, abra **Configurações → Sistema → IA**, ative o protocolo e copie a **URL principal**. Configure as ferramentas antes de conectar. Em uma sessão do Claude Code, registre o endpoint com `claude mcp add --transport http --scope local home-assistant '<URL principal>'` e use `/mcp` apenas se o método de autenticação anunciado pela instância for compatível. O cliente precisa alcançar a URL. Se o login não for compatível, mantenha o fluxo em arquivos. Essa conexão ficou sem teste.

- [Servidor MCP do Home Assistant](https://www.home-assistant.io/integrations/mcp_server/)
- [MCP no Claude Code](https://code.claude.com/docs/en/mcp)
- [Automações YAML](https://www.home-assistant.io/docs/automation/yaml/)
- [Conferência da configuração](https://www.home-assistant.io/actions/homeassistant.check_config/)

Confira também `python conferir.py novas-propostas.yaml` se tiver gerado uma proposta. A bancada reutilizável inclui [seis pedidos cotidianos](bancada/PEDIDOS.md), e [os exercícios de cena e painel](bancada/CENA-E-PAINEL.md) mostram o que comparar e como testar na interface.
