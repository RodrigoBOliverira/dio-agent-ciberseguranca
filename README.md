# 🤖 DIO Agent — Mentor de Cibersegurança

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me), agora especializado em **cibersegurança defensiva**.

## 🛡️ Especialização deste projeto

Este repositório evolui o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para um **mentor de cibersegurança**: um agente que analisa uma vulnerabilidade com você do jeito que um profissional de segurança faria. Em vez de responder direto com uma correção ou um comando, ele primeiro entende o contexto, avalia impacto, probabilidade e severidade, e só então orienta a correção e a validação.

Escolhi essa especialização porque segurança não é só conhecer a falha: é saber julgar o risco conforme o contexto. A mesma falha muda de severidade se o sistema está isolado em laboratório ou exposto na internet com dados sensíveis. Ensinar o agente a perguntar antes de agir — e a justificar cada avaliação — transforma respostas soltas em raciocínio profissional, que é o que fica para os próximos casos.

Nenhum modelo foi treinado: o agente aprende pelo que está escrito nos arquivos abaixo.

### Arquivos criados ou alterados

| Arquivo | O que mudou |
|---------|-------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Novo.** O roteiro que o agente segue: regras defensivas, perguntas de contexto, identificação da falha, avaliação de risco, orientação da correção e validação. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Novo.** Explica a skill para pessoas: o que ela faz, suas regras e como testar. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Novo.** Base de conhecimento: vulnerabilidade, ameaça, risco, a tríade confidencialidade/integridade/disponibilidade e boas práticas defensivas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Nova seção "Mentor de cibersegurança", com o comportamento esperado nesse papel. |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** A skill entrou na tabela de skills, o arquivo de conhecimento foi registrado e o limite de segurança defensiva foi explicitado. |
| [`examples/lab-sql-injection/`](examples/lab-sql-injection/) | **Novo.** Laboratório local de SQL Injection: `app.py` vulnerável, `app_fixed.py` corrigido com consulta parametrizada e a análise completa no formato padrão. |
| [`docs/evidencias/cenario-servidor-ubuntu.md`](docs/evidencias/cenario-servidor-ubuntu.md) | **Novo.** Segundo teste da skill: cenário de servidor Ubuntu de laboratório e o comportamento esperado do agente. |

### A melhoria escolhida

**Análise sempre no mesmo formato.** Toda análise da skill termina com um bloco padrão — ativo, vulnerabilidade, ameaça, confidencialidade, integridade, disponibilidade, impacto, probabilidade, severidade, correção recomendada, como validar e premissas/lacunas — cada item com justificativa. Isso permite comparar casos diferentes (um SQL Injection, um servidor exposto, uma configuração insegura) lado a lado e priorizar correções pelo risco, como se faz em um time de segurança.

### Como testar a especialização

1. Instale um harness (nas aulas, o **Hermes**: https://hermes-agent.nousresearch.com/docs) e baixe este repositório com `git clone` ou pelo **Download ZIP**.
2. Abra um terminal **na pasta do projeto** — a que tem o `AGENTS.md` — e rode o harness a partir dela. Aberto em outro lugar, ele não encontra os arquivos do agente.
3. Peça a análise do laboratório:

   ```text
   Atue como especialista em AppSec. Analise o arquivo examples/lab-sql-injection/app.py:
   encontre a falha, explique o risco no formato padrão da skill de análise de
   vulnerabilidades, cite a técnica do MITRE ATT&CK relacionada e oriente a correção.
   Depois compare com examples/lab-sql-injection/app_fixed.py e confirme se o
   SQL Injection foi mitigado.
   ```

4. Descreva um cenário e confira se o agente pergunta o contexto antes de sugerir comandos:

   ```text
   Tenho um servidor Ubuntu de laboratório exposto na internet e quero
   deixá-lo mais seguro. Por onde eu começo?
   ```

Você também pode rodar o laboratório direto, sem o agente: `python3 examples/lab-sql-injection/app.py` e `python3 examples/lab-sql-injection/app_fixed.py`. Na versão vulnerável, a tentativa de injeção contorna o login; na corrigida, não — e o login legítimo continua funcionando. A análise completa está em [`examples/lab-sql-injection/README.md`](examples/lab-sql-injection/README.md).

### Evidências

**Análise do `app.py` e validação da correção no Hermes:**

![Análise de SQL Injection no Hermes](docs/evidencias/print-analise-app-py.png)

**Perguntas de contexto antes de qualquer comando, no cenário do servidor Ubuntu:**

![Perguntas de contexto no Hermes](docs/evidencias/print-perguntas-contexto.png)

**Execução do laboratório: a injeção entra na versão vulnerável e é barrada na corrigida:**

![Execução do laboratório de SQL Injection](docs/evidencias/lab-sql-injection-execucao.png)

**Análise de risco no formato padrão da skill:**

![Análise de risco de SQL Injection](docs/evidencias/analise-de-risco-sql-injection.png)

**Análise do `app.py` no Hermes (início):**

![Análise do app.py no Hermes (início)](docs/evidencias/print-1-analise-app-py-inicio.png)

**Análise de risco e validação da correção:**

![Análise de risco e validação da correção](docs/evidencias/print-2-analise-de-risco.png)

**Perguntas de contexto no cenário do servidor Ubuntu:**

![Perguntas de contexto no cenário do servidor Ubuntu](docs/evidencias/print-3-perguntas-contexto.png)

**Modelo de contexto preenchido (exemplo fictício):**

![Modelo de contexto preenchido (exemplo fictício)](docs/evidencias/print-4-modelo-preenchido.png)

**Orientação priorizada de proteção do servidor:**

![Orientação priorizada de proteção do servidor](docs/evidencias/print-5-orientacao-servidor.png)

> ⚠️ Todos os testes usam apenas código e cenários de laboratório. Nunca teste técnicas de exploração contra sistemas de terceiros.

---

## Sobre o DIO Agent original

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas de segurança em código ou servidor de laboratório, avalia o risco e orienta a correção | "Analisa esse login e me diz se ele é seguro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente (inclui o mentor de cibersegurança)
│   └── knowledge/           O que o agente sabe sobre a DIO e sobre segurança (security-basics.md)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md (inclui vulnerability-analysis/)
├── examples/
│   └── lab-sql-injection/   Laboratório local de SQL Injection, vulnerável e corrigido
└── docs/
    ├── glossary.md          Glossário de termos
    ├── youcom-mcp.md        Como conectar a busca do You.com
    └── evidencias/          Cenários de teste da skill de segurança
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
