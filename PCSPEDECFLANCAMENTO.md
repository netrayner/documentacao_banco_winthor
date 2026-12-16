# 📊 Tabela: PCSPEDECFLANCAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER | Identificador único do registro (PK) | CHAVE PRIMÁRIA (PK) | — |
| IDPLANOCONTAS | NUMBER(8,0) | Identificador da conta no plano de contas do SPED ECF | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Cód. da filial do lançamento | OPERACIONAL | — |
| HISTORICO | VARCHAR2(200) | Motivo ou finalidade do lançamento | OPERACIONAL | — |
| TIPOPERIODO | CHAR(1) | T = período trimestral ou A = período anual | OPERACIONAL | — |
| PERIODOLANC | NUMBER(2,0) | 1 a 4 para período trimestral e 1 a 12 para período anual | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano do lançamento | OPERACIONAL | — |
| DTCRIACAO | DATE | Data da criação do registro no banco de dados | OPERACIONAL | — |
| PREENCHIMENTOINCORRETO | CHAR(1) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
