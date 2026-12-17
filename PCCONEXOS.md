# 📊 Tabela: PCCONEXOS

> **Descrição (Oracle):** Tabela de integração com o sistema CONEXOS.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | VARCHAR2(8) | Indica a data do registro/processamento. | CHAVE PRIMÁRIA (PK) | — |
| CODPROCESSO | NUMBER(10,0) | Indica o código do processo. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(10,0) | Indica o código do produto. | CHAVE PRIMÁRIA (PK) | — |
| CODPEDIDO | NUMBER(10,0) | Indica o código do pedido. | CHAVE PRIMÁRIA (PK) | — |
| TIPO | NUMBER(1,0) | Indica o tipo do registro. | OPERACIONAL | — |
| HORA | VARCHAR2(6) | Indica a hora do registro/processamento. | OPERACIONAL | — |
| REFEXTPROCESSO | VARCHAR2(20) | Indica o referencia externa processo. | OPERACIONAL | — |
| QT | NUMBER(12,2) | Indica a quantidade. | OPERACIONAL | — |
| VUNIT | NUMBER(14,4) | Indica o valor unitário. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
