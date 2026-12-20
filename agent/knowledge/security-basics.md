# Fundamentos de segurança da informação

Base de conhecimento que o DIO Agent consulta ao atuar como mentor de cibersegurança, especialmente na skill `vulnerability-analysis`. São conceitos para ensinar e aplicar em análises defensivas, em ambiente próprio ou de laboratório.

## Conceitos essenciais

- **Ativo:** tudo que tem valor e precisa de proteção — um sistema, um código, um servidor, uma conta ou um conjunto de dados.
- **Vulnerabilidade:** uma fraqueza em um ativo que pode ser abusada. Exemplos: código que monta SQL concatenando entrada do usuário, senha fraca, software desatualizado, serviço exposto sem necessidade.
- **Ameaça:** quem ou o que pode abusar de uma vulnerabilidade — um atacante externo, um usuário mal-intencionado, um malware ou até um erro humano.
- **Risco:** a combinação da probabilidade de uma ameaça explorar uma vulnerabilidade com o impacto que isso causaria. Sem impacto ou sem probabilidade, o risco é baixo; com os dois altos, é crítico.
- **Impacto:** o tamanho do dano se a falha for explorada — dados vazados, sistema alterado, serviço fora do ar, prejuízo financeiro ou de reputação.
- **Probabilidade:** o quanto é provável a exploração acontecer — depende de exposição (internet ou rede local), facilidade técnica e necessidade de autenticação prévia.
- **Severidade:** a prioridade da correção, combinando impacto e probabilidade. Serve para decidir o que corrigir primeiro.

Uma frase para lembrar: **vulnerabilidade é a fraqueza, ameaça é quem pode abusá-la, risco é o que pode acontecer se isso ocorrer.**

## A tríade CIA

Toda análise de impacto pode ser organizada em três perguntas:

- **Confidencialidade:** só quem deve ver, vê? Uma falha aqui vaza dados. Exemplo: SQL Injection que expõe a tabela de usuários.
- **Integridade:** os dados continuam corretos e sem alteração indevida? Uma falha aqui permite modificar registros, saldos ou configurações.
- **Disponibilidade:** o sistema continua acessível para quem precisa? Uma falha aqui derruba ou trava o serviço.

Ao analisar um caso, avalie os três itens separadamente: uma mesma falha pode afetar muito a confidencialidade e pouco a disponibilidade, por exemplo.

## Referências que ajudam a nomear o problema

- **OWASP Top 10:** lista das categorias de risco mais comuns em aplicações web (como falhas de injeção e de controle de acesso). Ajuda a dar nome conhecido à falha encontrada.
- **MITRE ATT&CK:** catálogo de técnicas usadas por atacantes, organizado por táticas. Ajuda a conectar a falha com o comportamento que ela possibilita. Exemplo: aplicação exposta explorada remotamente pode se relacionar a **T1190 — Exploit Public-Facing Application**. Só mapeie quando a relação for clara.

## Boas práticas defensivas

- **Nunca confie na entrada do usuário.** Valide formato e tamanho no servidor, não só na tela.
- **Consultas parametrizadas** em banco de dados: separe o comando SQL dos dados, para a entrada nunca virar comando. É a correção da causa raiz do SQL Injection.
- **Princípio do menor privilégio:** cada usuário, serviço e conta só tem o acesso mínimo necessário. Se algo for comprometido, o estrago fica contido.
- **Senhas com hash apropriado** (algoritmos próprios para senha, com salt), nunca em texto puro e nunca com hash rápido genérico.
- **Mensagens de erro genéricas** para o usuário; detalhes técnicos vão para logs internos, sem dados sensíveis.
- **Atualizações em dia:** sistema operacional, dependências e frameworks. Muita exploração usa falha já corrigida pelo fabricante.
- **Exposição mínima:** só deixe acessível pela internet o que realmente precisa estar. Serviço interno fica na rede interna.
- **Acesso administrativo forte:** chaves em vez de senhas quando possível, autenticação em dois fatores e contas individuais (nada de conta compartilhada).
- **Backup testado:** cópia que nunca foi restaurada em teste é uma esperança, não um backup.
- **Logs e monitoramento:** registrar acessos e erros ajuda a perceber abuso e a entender o que aconteceu depois de um incidente.

## Como pensar como profissional de segurança

1. **Contexto antes de conclusão.** A mesma falha muda de severidade conforme exposição, dados envolvidos e ambiente.
2. **Corrija a causa raiz.** Remendo que bloqueia um sintoma costuma ser contornado; a correção estrutural resolve a classe inteira do problema.
3. **Valide a correção.** Repita o teste que revelou a falha e confirme também que o uso legítimo continua funcionando.
4. **Priorize pelo risco.** Nem toda falha é urgente: impacto e probabilidade decidem a ordem.
5. **Documente.** Registre falha, decisão, correção e validação. É assim que o aprendizado vira portfólio.

## Limites deste conhecimento

Estes fundamentos orientam análises de estudo em ambiente próprio ou de laboratório, com autorização. Eles não autorizam testar sistemas de terceiros. Diante de um incidente real ou de dados de outras pessoas, o caminho é acionar os responsáveis pelo sistema e, quando necessário, profissionais e canais oficiais.
