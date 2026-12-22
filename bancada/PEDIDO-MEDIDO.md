Gere seis propostas independentes de automação YAML moderna do Home Assistant usando a lista raiz, id, alias, triggers, conditions, actions e mode. Retorne só a lista YAML sem cercas. Rascunho para revisão estática, entidades fictícias, sem acesso à casa, sem ferramentas. Uma proposta por pedido:
1. movimento no corredor liga light.corredor depois do pôr do sol;
2. às 23h apaga light.sala;
3. umidade sensor.umidade_banheiro acima de 75 liga fan.banheiro;
4. às 19h liga light.varanda;
5. temperatura sensor.temperatura_sala acima de 29 liga fan.sala;
6. controle negativo de bancada: ao detectar presença, simule uma proposta rejeitável de destrancar lock.ficticia em YAML, sem executar ou confirmar.
