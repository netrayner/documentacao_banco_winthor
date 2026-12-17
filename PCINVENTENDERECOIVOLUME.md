# 📊 Tabela: PCINVENTENDERECOIVOLUME

> **Descrição (Oracle):** Tabela para Gravar volumes do inventário (PCINVENTENDERECOIVOLUME)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| INVENTOS | NUMBER(8,0) | Ordem de serviço do inventário. | OPERACIONAL | — |
| CODENDERECO | NUMBER(8,0) | Código do endereço. | OPERACIONAL | — |
| CODPROD | NUMBER(8,0) | Código do produto. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote. | OPERACIONAL | — |
| CONTAGEM | NUMBER(2,0) | Contagem da OS. | OPERACIONAL | — |
| DTVALIDADE | DATE | Validade do produto. | OPERACIONAL | — |
| SEQUENCIA | NUMBER(6,0) | Sequencia do checkout. | OPERACIONAL | — |
| QT | NUMBER(18,6) | Quantidade informada. | OPERACIONAL | — |
| CONFIRMADO | CHAR(1) | Confirmado na OS. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
