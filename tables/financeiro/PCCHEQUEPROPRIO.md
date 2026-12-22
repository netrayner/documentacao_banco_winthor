# 📊 Tabela: PCCHEQUEPROPRIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCHEQUE | NUMBER(10,0) | Número do cheque próprio | CHAVE PRIMÁRIA (PK) | — |
| NUMTALAO | NUMBER(10,0) | Número do talão do cheque | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente pra quem foi direcionado o cheque | CHAVE ESTRANGEIRA (FK) | [PCCLIENT](../core/PCCLIENT.md) |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| USUCADASTRO | NUMBER(8,0) | Usuário que cadastrou | OPERACIONAL | — |
| DTSUSTADO | DATE | Data em que o cheque foi sustado | OPERACIONAL | — |
| USUSUSTADO | NUMBER(8,0) | Usuário que sustou o cheque | OPERACIONAL | — |
| DTIMPRESSO | DATE | Data em que o cheque foi impresso | OPERACIONAL | — |
| USUIMPRESSO | NUMBER(8,0) | Usuário que imprimiu o cheque | OPERACIONAL | — |
| DTUTILIZADO | DATE | Data em que o cheque foi utilizado | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de Venda | CHAVE ESTRANGEIRA (FK) | [PCNFSAID](../vendas/PCNFSAID.md) |
| STATUS | VARCHAR2(1) | Situação do Cheque | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação | OPERACIONAL | — |
| IMPRTERCEIRO | VARCHAR2(1) | Indicador se o cheque foi impresso em teceiros | OPERACIONAL | — |
| USUREUTILIZADO | NUMBER(8,0) | Codígo do usuario que reutilizaou o cheque | OPERACIONAL | — |
| DTREUTILIZADO | DATE | Data de reutilização do cheque | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
