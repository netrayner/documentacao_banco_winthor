# 📊 Tabela: PCFUNDOMULTIFILIALLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data de movimentação do fundo | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Código do comprador | OPERACIONAL | — |
| CODFUNDO | NUMBER(8,0) | Código do fundo multifilial | OPERACIONAL | — |
| CODFORNEC | NUMBER(8,0) | Código do fornecedor | OPERACIONAL | — |
| VALORANT | NUMBER(18,6) | Valor anterior | OPERACIONAL | — |
| VALOR | NUMBER(18,6) | Valor corrente | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(40) | Programa que fez a movimentação | OPERACIONAL | — |
| USUARIO | VARCHAR2(40) | Usuario que fez a movimentação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
