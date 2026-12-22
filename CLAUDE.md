# Casa com Claude Code

- Trabalhe apenas na cópia de bancada. Use entidades fictícias ou uma lista de IDs fornecida por mim; nunca procure tokens ou conecte ao MCP por conta própria.
- Antes de editar, gere um backup dos arquivos a alterar fora da árvore publicada. Mostre o diff. Aguarde revisão antes de copiar para o Home Assistant.
- Fechadura, alarme e gás exigem confirmação humana por ação e ficam fora dos exemplos do kit. Nunca aplique ou teste essas ações por conta própria.
- Rode `python3 conferir.py config/automacoes.yaml`. O resultado é uma triagem estrutural de um subconjunto YAML.
- Havendo Home Assistant de teste, peça que o operador rode `homeassistant.check_config` antes de carregar, e confira entidades, traços e efeitos reais.
