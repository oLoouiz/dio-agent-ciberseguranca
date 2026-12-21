# 🧪 Laboratório

Código de teste para validar a skill de análise de vulnerabilidades. Tudo roda localmente, com um banco SQLite em memória, sem rede e sem dependências além do Python 3.

> ⚠️ O `app_vulneravel.py` é **propositalmente inseguro**. Use só para estudo, na sua máquina.

| Arquivo | O que é |
|---------|---------|
| `app_vulneravel.py` | Login que monta o SQL juntando o texto digitado (SQL Injection, senha em texto puro, SQL impresso na tela) |
| `app.py` | Versão corrigida: consulta parametrizada, senha com hash PBKDF2 e salt, comparação em tempo constante e limite de tentativas |

## Como reproduzir

```bash
python lab/app_vulneravel.py
```

1. Login normal: usuário `luiz`, senha `lab-2026` → entra.
2. Injeção: usuário `admin' --`, qualquer senha → **entra como admin sem saber a senha**. O `--` transforma o resto do SQL em comentário, e a checagem de senha some.

```bash
python lab/app.py
```

3. A mesma injeção agora é tratada como um nome de usuário comum, e o login é recusado.
4. Depois de 3 tentativas erradas, o programa encerra.
