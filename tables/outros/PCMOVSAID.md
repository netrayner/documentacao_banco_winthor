# 📊 Tabela: PCMOVSAID

> **Descrição (Oracle):** Tabela das saídas do contacorrente Entrada/Saída.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Cód.Filial. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSENT | NUMBER(10,0) | Num.Trans.Entrada. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Num.Trans.Saida. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Cód.Produto. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data. | OPERACIONAL | — |
| QTCONT | NUMBER(20,6) | Qt.saída. | OPERACIONAL | — |
| NUMSEQENT | NUMBER(5,0) | Número sequencial do item na entrada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
