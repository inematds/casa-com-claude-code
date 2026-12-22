# Exercícios de cena e painel em uma cópia

## Cena de leitura

Peça ao Claude Code: “Faça backup de uma cópia de config/cenas.yaml e proponha uma nova cena chamada Leitura no fim da tarde. Use a entidade fictícia light.sala no estado ligado. Mostre o arquivo e o diff sem abrir Home Assistant.”

Na proposta, procure uma entrada com `id`, `name` e `entities`. A lista deve ter apenas `light.sala` abaixo de `entities` para esta cena. Compare com `config/cenas.yaml`. Uma cena define estados desejados, sem escolher quando aplicá-los.

## Painel do corredor

Peça: “Em uma cópia de config/painel.yaml, faça backup e proponha uma página que mostre light.corredor e sensor.umidade_banheiro num cartão de entidades. Mostre a lista antes e depois sem conectar à casa.”

Confira a sequência `views`, `cards` e `entities` e os dois nomes. Compare com `config/painel.yaml`. O conferidor do kit é para automações e não é o teste dessas duas propostas.

## Da cópia para uma instalação de teste

1. Abra Configurações → Sistema → Backups e crie um backup antes de alterar arquivos.
2. Em Ferramentas de desenvolvedor → Estados, encontre o identificador da lâmpada ou ventilador. Revise exatamente qual aparelho ele representa.
3. Abra Configurações → Automações e cenas. Para começar com uma automação, crie uma entrada desativada e use a opção **Editar em YAML**. Cole um item sem os marcadores da lista raiz e troque apenas os IDs fictícios pelos do ambiente de teste. Para painel e cena, siga os editores equivalentes ou as opções de configuração em YAML descritas na documentação oficial.
4. Rode a ação `homeassistant.check_config` em Ferramentas de desenvolvedor → Ações, revise os erros e preserve o backup. Só depois faça o teste supervisionado com um aparelho simples. A aba de traços da automação mostra quais etapas executaram.
