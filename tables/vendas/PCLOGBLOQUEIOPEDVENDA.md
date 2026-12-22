# 📊 Tabela: PCLOGBLOQUEIOPEDVENDA

> **Descrição (Oracle):** Tabela para LOG de bloqueio de pedido de venda

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número de pedido de venda. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data de inclusão do motivo. | CHAVE PRIMÁRIA (PK) | — |
| CODMOTIVO | NUMBER(6,0) | Código de motivo de bloqueio. | CHAVE PRIMÁRIA (PK) | — |
| CODMOTBLOQUEIO | NUMBER(8,0) | Código do bloqueio comercial. | OPERACIONAL | — |
| MOTIVOPOSICAO | VARCHAR2(60) | Motivo do bloqueio do pedido. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
