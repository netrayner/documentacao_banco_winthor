# 📊 Tabela: PCSPEDECFM310

> **Descrição (Oracle):** Contas contábeis relacionadas ao lançamento da parte A do LALUR. Relaciona os saldos de contas contábeis ao M300

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador único do registro (PK) | CHAVE PRIMÁRIA (PK) | — |
| IDLANCAMENTO | NUMBER | ID da tabela PCSPEDECFLANCAMENTO | CHAVE ESTRANGEIRA (FK) | [PCSPEDECFLANCAMENTO](PCSPEDECFLANCAMENTO.md) |
| CODPLANOCONTA | NUMBER(5,0) | Código do plano de contas | CHAVE ESTRANGEIRA (FK) | [PCMODELOPC](../outros/PCMODELOPC.md) |
| CODREDUZIDO_PC | VARCHAR2(12) | Código da conta relacionada | CHAVE ESTRANGEIRA (FK) | [PCMODELOPC](../outros/PCMODELOPC.md) |
| SALDOFINAL | NUMBER(22,4) | Saldo final calculado | OPERACIONAL | — |
| SALDOFINALDC | CHAR(1) | Sinal (D/C) do saldo final | OPERACIONAL | — |
| SALDOUTILIZADO | NUMBER(22,4) | Saldo utilizado calculado | OPERACIONAL | — |
| SALDOUTILIZADODC | CHAR(1) | Sinal (D/C) do saldo utilizado | OPERACIONAL | — |
| SALDORELACIONAMENTO | NUMBER(22,4) | Saldo do relacionamento calculado | OPERACIONAL | — |
| SALDORELACIONAMENTODC | CHAR(1) | Sinal (D/C) do saldo do relacionamento | OPERACIONAL | — |
| LALUR | CHAR(1) | S = LALUR ou N = LACS | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro no banco de dados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
