# 📊 Tabela: PCLOTEPREENT

> **Descrição (Oracle):** Tabela para armazenar os lotes registrados para os itens das pré-entradas de compras.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Campo para armazenar número da transação da pré-entrada. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Campo para armazenar código do produto que possua lote informado na pré-entrada. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Campo para armazenar o número do lote informado para o produto da pré-entrada. | OPERACIONAL | — |
| QT | NUMBER(19,3) | Campo para armazenar a quantidade do lote informado para o produto da pré-entrada. | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade do lote informado para o produto da pré-entrada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
