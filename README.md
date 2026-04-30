# Sistema de Gestão de Peças, Qualidade e Armazenamento

> Trabalho da disciplina **Algoritmos e Lógica de Programação** — UniFECAF
> Desafio de Automação Digital: protótipo em Python para controle de produção e qualidade.

---

## 📋 Sobre o Projeto

Este sistema simula uma estação de inspeção automatizada em uma linha de montagem industrial. Cada peça produzida é cadastrada com seus dados (id, peso, cor e comprimento) e o programa decide automaticamente se ela está **aprovada** ou **reprovada**, segundo critérios de qualidade pré-definidos. As peças aprovadas são armazenadas em **caixas com capacidade máxima de 10 peças**; quando uma caixa enche, ela é fechada e uma nova é iniciada.

### Critérios de Aprovação

| Atributo     | Faixa/Valor aceito        |
|--------------|---------------------------|
| Peso         | entre **95g e 105g**      |
| Cor          | **azul** ou **verde**     |
| Comprimento  | entre **10cm e 20cm**     |

Se a peça não atender a **algum** dos critérios, ela é reprovada — e o sistema registra **todos** os motivos da reprovação.

---

## 🧠 Funcionamento Resumido

1. O usuário escolhe uma opção no menu interativo.
2. Ao cadastrar uma peça, o sistema avalia os três critérios.
   - Aprovada → vai para a caixa em uso.
   - Reprovada → vai para a lista de reprovadas, com os motivos.
3. Quando a caixa atinge 10 peças, ela é **fechada** e uma nova é aberta automaticamente.
4. O usuário pode listar peças, remover peças, ver as caixas fechadas e gerar um relatório consolidado.

---

## ▶️ Como Rodar o Programa

### Pré-requisitos

- **Python 3.8** ou superior instalado.
  - Verifique no terminal: `python --version` ou `python3 --version`.
- Não há dependências externas — o programa usa apenas a biblioteca padrão do Python.

### Passo a passo

1. Clone o repositório (ou baixe o arquivo `sistema_pecas.py`):
   ```bash
   git clone https://github.com/SEU-USUARIO/sistema-gestao-pecas.git
   cd sistema-gestao-pecas
   ```
2. Execute o programa:
   ```bash
   python sistema_pecas.py
   ```
   ou, em sistemas onde `python` é a versão 2:
   ```bash
   python3 sistema_pecas.py
   ```
3. Use o menu interativo. Para sair, escolha a opção **0**.

---

## 📑 Menu do Sistema

```
========================================
   SISTEMA DE GESTÃO DE PEÇAS - v1.0
========================================
 1. Cadastrar nova peça
 2. Listar peças aprovadas/reprovadas
 3. Remover peça cadastrada
 4. Listar caixas fechadas
 5. Gerar relatório final
 0. Sair
========================================
```

---

## 💡 Exemplos de Entradas e Saídas

### Exemplo 1 — Peça aprovada

**Entrada:**
```
Escolha uma opção: 1
ID da peça: P001
Peso (g): 100
Cor: azul
Comprimento (cm): 15
```

**Saída:**
```
✔ Peça 'P001' APROVADA e armazenada.
```

### Exemplo 2 — Peça reprovada (vários motivos)

**Entrada:**
```
Escolha uma opção: 1
ID da peça: P002
Peso (g): 80
Cor: vermelho
Comprimento (cm): 5
```

**Saída:**
```
✘ Peça 'P002' REPROVADA pelos motivos:
   - peso fora do padrão (80.0g — esperado entre 95.0g e 105.0g)
   - cor inválida ('vermelho' — esperado azul ou verde)
   - comprimento fora do padrão (5.0cm — esperado entre 10.0cm e 20.0cm)
```

### Exemplo 3 — Fechamento automático de caixa

Após cadastrar a 10ª peça aprovada:
```
📦 Caixa #1 fechada com 10 peças. Nova caixa iniciada.
```

### Exemplo 4 — Relatório final

```
========================================
        RELATÓRIO FINAL DE PRODUÇÃO
========================================
Total de peças aprovadas:        11
Total de peças reprovadas:       1
Caixas fechadas (10 peças):      1
Peças na caixa em uso:           1
Total de caixas utilizadas:      2

--- Motivos de reprovação ---
  • Peso fora do padrão: 1 ocorrência(s)
  • Cor inválida: 1 ocorrência(s)
  • Comprimento fora do padrão: 1 ocorrência(s)
========================================
```

---

## 🏗️ Estrutura do Código

| Função                  | Responsabilidade                                              |
|-------------------------|---------------------------------------------------------------|
| `ler_float` / `ler_texto` | Validação das entradas digitadas pelo usuário                |
| `avaliar_peca`          | Aplica os 3 critérios e retorna aprovação + motivos           |
| `armazenar_em_caixa`    | Coloca a peça na caixa atual e fecha quando atinge 10         |
| `cadastrar_peca`        | Coleta dados, avalia e armazena                               |
| `listar_pecas`          | Mostra aprovadas e reprovadas                                 |
| `remover_peca`          | Remove uma peça pelo ID                                       |
| `listar_caixas_fechadas`| Exibe todas as caixas já completas                            |
| `gerar_relatorio`       | Consolida totais e motivos de reprovação                      |
| `main`                  | Loop principal com o menu interativo                          |

### Estruturas de dados

- `pecas_aprovadas` — lista de dicionários com peças aprovadas.
- `pecas_reprovadas` — lista de dicionários com peças reprovadas (incluindo `motivos`).
- `caixas_fechadas` — lista de listas; cada elemento é uma caixa com 10 peças.
- `caixa_atual` — caixa em uso, recebe peças até completar 10.

---

## 🚀 Próximos Passos (sugestões de evolução)

- Persistência em arquivo (CSV ou JSON) para não perder dados ao fechar o programa.
- Integração com sensores reais (peso/balança, câmera para a cor, paquímetro digital).
- Dashboard web (Flask/Streamlit) com indicadores de qualidade em tempo real.
- Aplicação de IA (visão computacional) para detectar a cor automaticamente.

---

## 👤 Autor

Trabalho acadêmico — disciplina de Algoritmos e Lógica de Programação.
