# Casa com Claude Code

[![Casa com Claude Code](guia/assets/banner.jpg)](https://inematds.github.io/casa-com-claude-code/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Descreva uma rotina da casa ao Claude Code e confira o arquivo antes de levar a ideia ao Home Assistant, a plataforma que coordena os dispositivos da casa. O kit mostra como preparar uma automação, uma cena e um painel em uma cópia separada. Você consegue fazer a primeira conferência sem ligar nenhum aparelho.

[Guia e trilha](https://inematds.github.io/casa-com-claude-code/guia/) · [Construir do zero](PLAYBOOK.md) · [Bancada](bancada/)

As três visões estão disponíveis: trilha no guia, implementação no playbook e kit neste repositório.

🎬 Vídeo: em produção.

## Instalação técnica

Use Python 3 com PyYAML. O conferidor é gratuito. A geração com Claude Code usou assinatura ativa.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'PyYAML>=6,<7'
python conferir.py config/automacoes.yaml
```

## O processo, do início ao fim

1. 🧠 Copie o projeto e reserve uma cópia dos arquivos antes de editar. Comece pelas instruções em [CLAUDE.md](CLAUDE.md).
2. 🤖 Leia [os pedidos](bancada/PEDIDOS.md) e faça uma proposta em YAML pela assinatura do Claude Code. Use entidades inventadas nesta etapa.
3. ⚙️ Rode `python3 conferir.py bancada/propostas.yaml`. Medido em 22/12/2026 nesta máquina: cinco passaram, uma proposta de destrancar fechadura fictícia foi barrada, com código 1.
4. ⚙️ Rode `python3 conferir.py config/automacoes.yaml`. As cinco automações de exemplo passam com código 0.
5. 🧠 Em uma instalação de teste, faça um backup, ajuste os nomes das entidades e mescle os exemplos de configuração. Peça ao operador para rodar `homeassistant.check_config` e conferir o traço e o comportamento de cada regra isoladamente antes de usar na casa. Não testado em casa real.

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
