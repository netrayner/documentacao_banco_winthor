# 📊 Tabela: PCMOVENT_SII

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSENT | NUMBER(10,0) | Num.Trans.Entrada. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código Produto. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data. | OPERACIONAL | — |
| QTCONT | NUMBER(20,6) | Qt.Entrada. | OPERACIONAL | — |
| SALDO | NUMBER(20,6) | Saldo Entrada. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
