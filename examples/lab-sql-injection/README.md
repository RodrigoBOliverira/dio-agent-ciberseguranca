# Laboratório: SQL Injection no login

Exemplo usado para testar a skill `vulnerability-analysis`. Tudo roda localmente, com banco SQLite em memória e usuários fictícios. **Não teste estas técnicas contra sistemas de terceiros.**

## Arquivos

- [`app.py`](app.py) — versão vulnerável: o login monta o SQL concatenando o nome e a senha digitados.
- [`app_fixed.py`](app_fixed.py) — versão corrigida: o login usa consulta parametrizada.

## Como rodar

```bash
python3 app.py
python3 app_fixed.py
```

Resultado observado neste laboratório:

```text
$ python3 app.py
Login correto (admin): True
Login com senha errada: False
Tentativa de SQL Injection no laboratório: True

$ python3 app_fixed.py
Login correto (admin): True
Login com senha errada: False
Tentativa de SQL Injection no laboratório: False
```

Ou seja: na versão vulnerável, a entrada maliciosa contorna a verificação de senha; na versão corrigida, a mesma entrada é tratada apenas como um nome de usuário inexistente, e o login legítimo continua funcionando.

## Análise no formato padrão da skill

## Análise de risco
- **Ativo:** função de login em Python com SQLite, em laboratório local (`app.py`).
- **Vulnerabilidade:** SQL Injection — a consulta é montada concatenando a entrada do usuário ao texto do SQL (categoria de injeção do OWASP Top 10).
- **Ameaça:** em um sistema real exposto, um atacante remoto sem conta poderia abusar da falha a partir da tela de login, em nível conceitual, para contornar a autenticação ou acessar dados do banco.
- **Confidencialidade:** alto — a falha pode expor dados guardados no banco, incluindo registros de usuários.
- **Integridade:** médio — dependendo das permissões do banco, consultas injetadas poderiam alterar dados.
- **Disponibilidade:** baixo neste laboratório; em produção, consultas abusivas poderiam degradar o serviço.
- **Impacto:** alto — contornar o login compromete a principal barreira de acesso do sistema.
- **Probabilidade:** alta em um sistema exposto à internet, pois a tela de login é pública e a técnica é conhecida; neste laboratório isolado, o risco prático é apenas de estudo.
- **Severidade:** alta (crítica se o sistema real estiver exposto com dados sensíveis) — impacto alto combinado com probabilidade alta fora do laboratório.
- **Correção recomendada:** usar consulta parametrizada, separando o comando SQL dos dados digitados (`app_fixed.py`).
- **Como validar:** repetir o mesmo teste do laboratório na versão corrigida e confirmar que a injeção retorna `False`, o login correto retorna `True` e a senha errada retorna `False`.
- **Premissas e lacunas:** análise feita sobre código de laboratório com senhas fictícias em texto puro; em um sistema real, também seria necessário hash apropriado de senhas, conta de banco com menor privilégio e mensagens de erro genéricas.

Relação com o MITRE ATT&CK: em um sistema real exposto à internet, explorar essa falha se relaciona à técnica **T1190 — Exploit Public-Facing Application**, porque o ponto de entrada é uma aplicação acessível publicamente. No laboratório local, o mapeamento é apenas didático.

## Prompt para reproduzir no agente

```text
Atue como especialista em AppSec. Analise o arquivo examples/lab-sql-injection/app.py:
encontre a falha, explique o risco no formato padrão da skill de análise de
vulnerabilidades, cite a técnica do MITRE ATT&CK relacionada e oriente a correção.
Depois compare com examples/lab-sql-injection/app_fixed.py e confirme se o
SQL Injection foi mitigado.
```
