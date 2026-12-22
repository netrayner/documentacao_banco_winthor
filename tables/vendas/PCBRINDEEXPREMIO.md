# 📊 Tabela: PCBRINDEEXPREMIO

> **Descrição (Oracle):** Tabela de prêmio do brinde express (PCBRINDEEXPREMIO)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBREX | NUMBER(6,0) | Código da campanha. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto em campanha. | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(18,6) | Quantidade do produto em campanha. | OPERACIONAL | — |
| GRUPOREGRA | NUMBER(6,0) | Código do grupo da regra. | CHAVE PRIMÁRIA (PK) | — |
| QTMAXBRINDES | NUMBER(18,6) | Quantidade máxima de brindes. | OPERACIONAL | — |
| QTBRINDESDISP | NUMBER(18,6) | Quantidade disponivel para o brinde. | OPERACIONAL | — |
| ACEITAMULTIPLO | VARCHAR2(1) | S/"N", determina se a campanha irá multiplicar os brindes conforme a quantidade de vezes em que o pedido atender as regras. | OPERACIONAL | — |
| QTMAXMULTIPLO | NUMBER(6,0) | Quantida máxima multiplo. | OPERACIONAL | — |
| SUBSTBRINDEPORSIMILAR | VARCHAR2(1) | "S"/"N", determina se a campanha poderá substituir o brinde por produto similar caso não possua estoque para este. | OPERACIONAL | — |
| QTMAXBRINDESCLI | NUMBER(18,6) | Qtde máx. de brindes para cliente por item. | OPERACIONAL | — |
| QTMAXBRINDESSUPERV | NUMBER(18,6) | Quantidade máxima de brindes por Supervisor | OPERACIONAL | — |
| QTMAXBRINDESRCA | NUMBER(18,6) | Quantidade máxima de brindes por RCA | OPERACIONAL | — |
| CODFILIALEMB | VARCHAR2(2) | Código filial da embalagem usada para o brinde | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código auxiliar da embalagem usada para o brinde | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
