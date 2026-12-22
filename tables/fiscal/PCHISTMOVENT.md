# 📊 Tabela: PCHISTMOVENT

> **Descrição (Oracle):** Tabela de histórico das entradas do conta corrente Entrada/Saída.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código Filial. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSENT | NUMBER(10,0) | Num.Trans.Entrada. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código Produto. | CHAVE PRIMÁRIA (PK) | — |
| DTSAIDA | DATE | Data. | CHAVE PRIMÁRIA (PK) | — |
| QTCONT | NUMBER(20,6) | Qt.Entrada. | OPERACIONAL | — |
| SALDO | NUMBER(20,6) | Saldo Entrada. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | NUMERO DE TRANSAÇÃO DE VENDA | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
