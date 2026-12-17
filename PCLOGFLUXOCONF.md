# 📊 Tabela: PCLOGFLUXOCONF

> **Descrição (Oracle):** Tabela de log de fluxo de conferência de itens de pedido.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCAR | NUMBER(10,0) | Numero do carregamento do conferido. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Numero do pedido conferido. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto conferido. | OPERACIONAL | — |
| CODFUNCCONF | NUMBER(8,0) | Codigo do conferente do pedido. | OPERACIONAL | — |
| CODFUNCSEP | NUMBER(8,0) | Codigo do separador do pedido. | OPERACIONAL | — |
| QTCONFERIDA | NUMBER(20,6) | Quantidade conferida do produto. | OPERACIONAL | — |
| DATACONF | DATE | Data/hora de conferencia do produto. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Lote atribuido na conferência dos itens do produto. | OPERACIONAL | — |
| NUMCAIXA | VARCHAR2(10) | Numero da caixa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
