# 📊 Tabela: PCMOVENT

> **Descrição (Oracle):** Tabela das entradas do contacorrente Entrada/Saída.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Num.Trans.Entrada. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código Produto . | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data. | OPERACIONAL | — |
| QTCONT | NUMBER(20,6) | Qt.Entrada. | OPERACIONAL | — |
| SALDO | NUMBER(20,6) | Saldo Entrada. | OPERACIONAL | — |
| NUMSEQ | NUMBER(5,0) | Número sequencial do item referente a entrada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
