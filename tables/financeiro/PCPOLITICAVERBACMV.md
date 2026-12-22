# 📊 Tabela: PCPOLITICAVERBACMV

> **Descrição (Oracle):** Tabela de políticas para aplicação de Verba no CMV de venda.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da política para aplicação e verba CMV, este campo será gerado automaticamente sequence). | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(10,0) | Código do cliente para aplicação de verba CMV. | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do departamento para aplicação de verba CMV. | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da seção para aplicação de verba CMV. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto para aplicação de verba CMV. | OPERACIONAL | — |
| DTINICIO | DATE | Data de validade inicial da política para aplicação de verba CMV. | OPERACIONAL | — |
| DTFIM | DATE | Data de validade final da política para aplicação de verba CMV. | OPERACIONAL | — |
| PERCVERBACMV | NUMBER(8,4) | Percentual da verba CMV a ser aplicado no pedido de venda. | OPERACIONAL | — |
| CODREDE | NUMBER(4,0) | Código da rede de clientes | OPERACIONAL | — |
| ALTERACONTACORRENTE | VARCHAR2(1) | Alterar o conta corrente do RCA | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
