# 📊 Tabela: PCMEDIATEMPOAPROVACAONFE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Numero da transação do documento | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(1) | Tipo de movimentação do documento(E= Entrada/ S=Saida | OPERACIONAL | — |
| EVENTO | VARCHAR2(100) | Identifica qual tipo do evento aconteceu com a nota no momento | OPERACIONAL | — |
| DATAHORAEVENTO | DATE | Data e hora que aconteceu o evento no documento | OPERACIONAL | — |
| TIPODOC | VARCHAR2(4) | Tipo do documento(Valores: NFE, CTE, MDFE, CCE) | OPERACIONAL | — |
| SITUACAONFE | NUMBER(10,0) | Situação do documento, no momento do evento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
