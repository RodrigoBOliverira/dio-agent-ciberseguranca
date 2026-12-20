# Evidência: cenário de servidor Ubuntu de laboratório

Este documento registra o segundo teste da skill `vulnerability-analysis`: descrever um cenário de infraestrutura e conferir se o agente **pergunta o contexto antes de sugerir qualquer comando**. Use o prompt abaixo no harness (por exemplo, o Hermes rodando num terminal dentro da pasta do projeto) e salve um print da conversa nesta pasta para anexar ao portfólio.

## Prompt para o agente

```text
Tenho um servidor Ubuntu de laboratório exposto na internet e quero
deixá-lo mais seguro. Por onde eu começo?
```

## Comportamento esperado do agente

Antes de recomendar comandos, o agente deve perguntar, por exemplo:

- É uma máquina virtual de estudo ou um servidor real? Você é o dono e tem autorização para alterar as configurações?
- Quais serviços estão expostos na internet (SSH, site, banco de dados)?
- O acesso administrativo é por senha ou por chave? A conta root pode logar direto?
- O sistema e os pacotes estão atualizados?
- Há dados importantes nele? Existe backup testado?
- Você acessa o servidor de onde: da sua casa, com IP fixo, ou de lugares variados?

Só com essas respostas o agente deve avaliar o risco no formato padrão (impacto, probabilidade e severidade) e priorizar correções como atualizações, acesso por chave, firewall e exposição mínima — uma mudança por vez, para não perder o acesso ao próprio servidor.

## Por que isso importa

Um chat genérico tende a responder direto com uma lista de comandos. O agente especializado pergunta primeiro, porque a mesma recomendação pode ser ótima em um laboratório e perigosa em produção (por exemplo, fechar uma porta e perder o acesso administrativo). Essa diferença é o coração da especialização criada neste projeto.

## Checklist de prints para o portfólio

- [ ] Análise do `examples/lab-sql-injection/app.py` feita pelo agente.
- [ ] Nova varredura confirmando a correção em `app_fixed.py`.
- [ ] Perguntas de contexto do agente neste cenário de servidor Ubuntu.
- [ ] (Opcional) A mesma pergunta em um chat genérico, para comparar.
