# 📊 Tabela: PCTRANSFINTEGRACAO

> **Descrição (Oracle):** Transferências de produtos, integrado com sistema P2K.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Identificador único da transação da venda. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Identificador único da transação. | OPERACIONAL | — |
| NUMTRANSF | NUMBER(8,0) | Identificador único da transferência. | OPERACIONAL | — |
| DATA | DATE | Data da movimentação. | OPERACIONAL | — |
| FILIALORIGEM | VARCHAR2(2) | Filial de venda do produto. | OPERACIONAL | — |
| FILIALDESTINO | VARCHAR2(2) | Filial de retirada do produto. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade de produto transferidos. | OPERACIONAL | — |
| PROCESSADO | VARCHAR2(1) | Status de processamento. | OPERACIONAL | — |
| NUMERO_PEDIDO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
