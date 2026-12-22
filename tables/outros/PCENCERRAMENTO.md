# 📊 Tabela: PCENCERRAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| CODENCERRAMENTO | NUMBER(38,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DATAINICIAL | DATE | Sem descrição | OPERACIONAL | — |
| DATAFINAL | DATE | Sem descrição | OPERACIONAL | — |
| SITUACAOESPECIAL | VARCHAR2(1) | Situação especial do encerramento | OPERACIONAL | — |
| CODCONFEXERCICIO | NUMBER(8,0) | Código do Exercício | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
