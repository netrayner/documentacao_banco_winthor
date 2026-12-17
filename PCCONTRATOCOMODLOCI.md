# 📊 Tabela: PCCONTRATOCOMODLOCI

> **Descrição (Oracle):** Tabela de produtos do contrato.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCONTRATO | NUMBER(8,0) | Indica o número do contrato. | CHAVE PRIMÁRIA (PK) | [PCCONTRATOCOMODLOC](PCCONTRATOCOMODLOC.md) |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | CHAVE PRIMÁRIA (PK) | — |
| VLLOCACAO | NUMBER(10,2) | Indica o valor de locação do produto. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Indica a transação de venda. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSENT | NUMBER(10,0) | Indica a transação de entrada. | OPERACIONAL | — |
| CODEQUIPAMENTO | NUMBER(10,0) | Código do equipamento comodatado. | CHAVE PRIMÁRIA (PK) | — |
| DTDEVOLUCAO | DATE | Data de devolução do item. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
