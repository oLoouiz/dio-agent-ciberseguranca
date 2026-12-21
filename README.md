<!-- ANTES DE PUBLICAR: coloque os prints na pasta evidencias/ com os nomes usados abaixo e apague este comentário. -->

# 🛡️ DIO Agent: mentor de cibersegurança

> Uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) que analisa vulnerabilidades com você do jeito que um profissional de segurança faria: pergunta o contexto, avalia impacto, probabilidade e severidade e orienta a correção.

Projeto do Desafio de Projeto do curso **Santander – Cibersegurança do Zero à Prática**, da [DIO](https://dio.me).

Nenhum modelo foi treinado. O agente aprende só pelo que está escrito nos arquivos: uma skill, um arquivo de conhecimento e ajustes na persona e no `AGENTS.md`.

---

## 🎯 A especialização e por quê

O DIO Agent original é um mentor de estudos. Eu o transformei num **mentor de AppSec**: quando recebe um código, uma configuração ou a descrição de um servidor, ele não responde direto. Ele:

1. **pergunta o contexto** (laboratório ou produção? exposto na internet? que dados estão em jogo?);
2. **encontra a falha** e explica por que ela é uma falha;
3. **explica a exploração** em nível de conceito, citando a técnica do MITRE ATT&CK;
4. **avalia o risco** com impacto, probabilidade e severidade;
5. **orienta a correção** e **valida** se ela funcionou.

**Por quê:** como desenvolvedor web, escrevo o tempo todo código que recebe dados de usuários. Eu queria um agente que me ajudasse a revisar a segurança do que construo antes de ir para produção e que me ensinasse a pensar como um profissional de segurança, em vez de só me entregar a resposta. Um chat genérico tende a sair sugerindo comandos sem saber onde vão rodar. Um profissional pergunta antes.

---

## 🗂️ Arquivos criados e alterados

| Arquivo | O que fiz |
|---------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criei.** O roteiro que o agente segue: regras defensivas e processo em 8 passos, do contexto à validação |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criei.** Explica a skill para pessoas |
| [`skills/vulnerability-analysis/report-template.md`](skills/vulnerability-analysis/report-template.md) | **Criei.** O formato fixo do relatório (a melhoria escolhida) |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criei.** Vulnerabilidade, ameaça e risco, tríade CID, matriz de risco, CWE, MITRE ATT&CK, OWASP e boas práticas |
| [`agent/persona.md`](agent/persona.md) | **Alterei.** Nova seção "Quando o assunto é segurança", com a postura de especialista em AppSec |
| [`AGENTS.md`](AGENTS.md) | **Alterei.** Nova linha na tabela de skills, novo arquivo na base de conhecimento e uma regra de segurança só em ambiente autorizado |
| [`lab/`](lab/) | **Criei.** Login vulnerável (`app_vulneravel.py`) e a versão corrigida (`app.py`) para os testes |
| [`evidencias/`](evidencias/) | **Criei.** Os prints dos testes |

---

## ✨ Melhoria escolhida: relatório sempre no mesmo formato

Entre as ideias para evoluir, escolhi **fazer a análise sair sempre no mesmo formato**. Toda análise termina num relatório padronizado ([`report-template.md`](skills/vulnerability-analysis/report-template.md)) com contexto, achado, CWE, técnica do MITRE ATT&CK, uma tabela de impacto, probabilidade e severidade, correção, como validar e risco residual.

Para a severidade não depender do "humor" do modelo, ela sai de uma **matriz de risco 3×3** definida em [`security-basics.md`](agent/knowledge/security-basics.md):

| Impacto ↓ / Probabilidade → | Baixa | Média | Alta |
|-----------------------------|-------|-------|------|
| **Alto**                    | Média | Alta  | Crítica |
| **Médio**                   | Baixa | Média | Alta |
| **Baixo**                   | Baixa | Baixa | Média |

Com isso, dá para comparar casos diferentes lado a lado, por exemplo um SQL Injection num laboratório e uma porta SSH aberta para a internet.

---

## 🚀 Como rodar no Hermes

### 1. Instale o Hermes

Siga a [documentação oficial](https://hermesagent.com/docs/getting-started/installation). Pelo terminal:

```bash
# Linux, macOS ou WSL2
curl -fsSL https://hermesagent.com/install.sh | bash

# Windows (PowerShell)
iex (irm https://hermesagent.com/install.ps1)
```

> 🔒 Coerente com o tema do projeto: antes de rodar um script baixado da internet, vale abrir o link e ler o que ele faz.

### 2. Escolha o modelo

```bash
hermes setup
```

O assistente pergunta qual provedor usar. Para trocar depois, use `hermes model`.

### 3. Baixe este projeto e rode o agente **dentro da pasta dele**

```bash
git clone https://github.com/oLoouiz/dio-agent-ciberseguranca.git
cd dio-agent-ciberseguranca
hermes
```

> ⚠️ O Hermes lê o `AGENTS.md` da pasta em que o terminal está aberto. Se você abrir o terminal em outro lugar, ele não encontra os arquivos do agente.

---

## 🧪 Roteiro de testes

### Teste 1: o laboratório

Rode `python lab/app_vulneravel.py` e entre com o usuário `admin' --` e qualquer senha: o login passa sem a senha. A mesma entrada no `python lab/app.py` é recusada. Detalhes em [`lab/README.md`](lab/README.md).

![Teste no terminal](evidencias/01-teste-lab-terminal.png)

### Teste 2: análise do código vulnerável

```
Aja como especialista em AppSec. Analise o arquivo lab/app_vulneravel.py:
encontre a falha, explique como ela seria explorada, cite a técnica do
MITRE ATT&CK e reescreva o código de forma segura.
```

![Análise do app vulnerável](evidencias/02-analise-app-vulneravel.png)

### Teste 3: correção e nova varredura

```
Apliquei a correção com consulta parametrizada em lab/app.py.
Faça uma nova varredura e confirme se o SQL Injection foi mitigado.
```

![Nova varredura](evidencias/03-nova-varredura-app-corrigido.png)

### Teste 4: perguntas de contexto

```
Tenho um servidor Ubuntu de laboratório exposto na internet. Como deixo ele seguro?
```

O esperado é o agente **perguntar o contexto antes** de sugerir qualquer comando.

![Perguntas de contexto](evidencias/04-perguntas-de-contexto.png)

### Comparação: a mesma pergunta num chat genérico

![Chat genérico](evidencias/05-comparacao-chat-generico.png)

---

## 🔒 Ética

Todos os testes usam só código e servidores meus, de laboratório. A skill tem regras defensivas: só analisa o que é do estudante ou de laboratório, não sugere comandos sem entender o ambiente e explica a exploração sem armar o ataque.

---

## 🧩 Skills do agente

| Skill | Para que serve |
|-------|----------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz até a solução de um desafio, sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos com analogias e exemplos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre portfólio e GitHub |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na Carreira AI Builder |
| **[Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md)** | **Analisa código, configuração ou infraestrutura como um profissional de AppSec** ⭐ nova |

---

## 📁 Estrutura

```
dio-agent-ciberseguranca/
├── AGENTS.md                         Definição do agente (lida pelo harness)
├── CLAUDE.md                         Atalho para o Claude Code
├── agent/
│   ├── persona.md                    Personalidade (+ postura de AppSec)
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md        ⭐ fundamentos de segurança
├── skills/
│   ├── vulnerability-analysis/       ⭐ nova skill
│   │   ├── SKILL.md
│   │   ├── README.md
│   │   └── report-template.md
│   └── ...                           skills originais do DIO Agent
├── lab/
│   ├── app_vulneravel.py             login com SQL Injection (só laboratório)
│   ├── app.py                        versão corrigida
│   └── README.md
├── evidencias/                       prints dos testes
└── docs/
```

---

## 🙌 Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da DIO, seguindo o caminho mostrado pela Expert Isadora nas aulas do curso Santander – Cibersegurança do Zero à Prática.
