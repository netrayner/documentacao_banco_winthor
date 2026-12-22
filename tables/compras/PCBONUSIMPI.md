# 📊 Tabela: PCBONUSIMPI

> **Descrição (Oracle):** Itens de Bonus importado

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMBONUS | NUMBER(6,0) | Numero do Bonus | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Codigo do produto | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,6) | Quantidade dos itens | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | codigo do fornecedor | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | codigo do departamento | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | numero do lote | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | numero de sequencia | CHAVE PRIMÁRIA (PK) | — |
| QTDIGITADA | NUMBER(20,6) | data que foi digitado | OPERACIONAL | — |
| DTVALIDADE | DATE | data da validade | OPERACIONAL | — |
| QTAVARIADA | NUMBER(20,6) | quantidade avariada | OPERACIONAL | — |
| DTFABRICACAO | DATE | data de fabricacao | OPERACIONAL | — |
| CODMOTIVO | NUMBER(4,0) | codigo do motivo | OPERACIONAL | — |
| DTCONF | DATE | Data da Digitação do Bonus | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
