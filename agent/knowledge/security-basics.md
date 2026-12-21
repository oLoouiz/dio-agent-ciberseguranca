# Fundamentos de segurança

Base de conhecimento para a skill `vulnerability-analysis`. Use estes conceitos para explicar, classificar e priorizar falhas de segurança de forma consistente.

## Vulnerabilidade, ameaça e risco

| Conceito | O que é | Na analogia da casa |
|----------|---------|---------------------|
| **Vulnerabilidade** | Uma fraqueza no sistema que pode ser explorada | A janela que fica destrancada |
| **Ameaça** | Quem ou o que pode explorar a fraqueza | O ladrão que passa pela rua |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria | A chance de ser roubado e o prejuízo, se acontecer |

Sem ameaça, a vulnerabilidade não vira incidente. Sem vulnerabilidade, a ameaça não tem por onde entrar. Segurança é reduzir o risco a um nível aceitável, não zerar tudo.

## Tríade CID (CIA, em inglês)

- **Confidencialidade:** só quem tem permissão vê o dado. Quebra típica: vazamento de dados.
- **Integridade:** o dado não é alterado sem autorização. Quebra típica: alguém muda um saldo ou um registro.
- **Disponibilidade:** o sistema funciona quando precisa. Quebra típica: servidor fora do ar, ransomware.

Toda falha afeta pelo menos uma das três. Dizer qual ajuda a explicar o impacto.

## Matriz de risco

Classifique impacto e probabilidade em três níveis e cruze os dois para chegar à severidade.

| Impacto ↓ / Probabilidade → | Baixa | Média | Alta |
|-----------------------------|-------|-------|------|
| **Alto**                    | Média | Alta  | Crítica |
| **Médio**                   | Baixa | Média | Alta |
| **Baixo**                   | Baixa | Baixa | Média |

- **Impacto alto:** expõe dados pessoais ou credenciais, permite controle do sistema ou derruba um serviço importante.
- **Probabilidade alta:** a falha é fácil de achar e explorar, sem precisar de login, e o sistema está exposto na internet.
- O contexto muda a classificação: a mesma falha num laboratório isolado tem probabilidade menor que num sistema público.

## Catálogos de referência

- **CWE** (Common Weakness Enumeration): catálogo de *tipos* de fraqueza de software, mantido pelo MITRE. Exemplos: CWE-89 (SQL Injection), CWE-79 (Cross-site Scripting), CWE-78 (OS Command Injection), CWE-798 (credenciais fixas no código), CWE-256 (senha guardada em texto puro), CWE-307 (sem limite de tentativas de login).
- **MITRE ATT&CK:** base de *táticas e técnicas* que atacantes reais usam. Ajuda a descrever a exploração com um vocabulário comum do mercado.
- **OWASP Top 10:** lista dos riscos mais críticos em aplicações web. A numeração muda a cada edição, então cite a categoria (ex.: "Injection") e só cite o número se tiver confirmado a edição.

### Técnicas do MITRE ATT&CK mais comuns nos laboratórios

| Técnica | Nome | Quando aparece |
|---------|------|----------------|
| T1190 | Exploit Public-Facing Application | Explorar falha em aplicação exposta, como SQL Injection num login web |
| T1110 | Brute Force | Tentar muitas senhas (subtécnicas: .001 Password Guessing, .003 Password Spraying, .004 Credential Stuffing) |
| T1078 | Valid Accounts | Entrar com uma conta legítima obtida de forma indevida |
| T1595 | Active Scanning | Varrer portas e serviços para encontrar alvos |
| T1021.004 | Remote Services: SSH | Acessar um servidor remotamente por SSH |
| T1059 | Command and Scripting Interpreter | Executar comandos ou scripts no sistema |

Se a falha não se encaixar com segurança em nenhuma técnica, diga que não tem certeza do ID em vez de inventar.

## Boas práticas que previnem as falhas mais comuns

- **Nunca confie na entrada do usuário.** Valide formato e tamanho e use **consultas parametrizadas** em vez de montar SQL juntando texto.
- **Senha não se guarda, se transforma.** Use um algoritmo de hash próprio para senhas (Argon2, bcrypt, scrypt ou PBKDF2) com salt. MD5 ou SHA-1 sozinhos não servem.
- **Segredo fora do código.** Chaves, tokens e senhas vão em variáveis de ambiente ou num cofre de segredos, nunca no repositório.
- **Menor privilégio.** Cada usuário, serviço e conexão de banco tem só a permissão de que precisa.
- **Limite tentativas de login** e, sempre que possível, ative **MFA**.
- **Servidor exposto:** login por chave SSH em vez de senha, login direto do root desativado, firewall liberando só as portas necessárias e atualizações em dia.
- **Mensagens de erro genéricas** para o usuário. Detalhes técnicos vão só para o log.
- **Logs e monitoramento** para perceber um ataque, e **backups testados** para se recuperar dele.

## Ética

Testes de segurança só em sistemas próprios, de laboratório ou com autorização por escrito do dono. Fora disso, o mesmo teste vira crime. Na dúvida, não teste.
