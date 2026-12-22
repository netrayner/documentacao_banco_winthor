# 📊 Tabela: PCLOGTRANSFNFCARREG

> **Descrição (Oracle):** Tabela de log de transferência de NF entre carregamentos.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMNOTA | NUMBER(10,0) | Indica o número da nota. | OPERACIONAL | — |
| NUMCARATUAL | NUMBER(10,0) | Indica o número do carregamento atual. | OPERACIONAL | — |
| NUMCARANTERIOR | NUMBER(10,0) | Indica o número do carregamento anterior. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Indica o número da transição da NF. | OPERACIONAL | — |
| DTTRANSF | DATE | Indica a data de transferência das NFs. | OPERACIONAL | — |
| MOTIVOTRANSF | VARCHAR2(200) | Indica o motivo da transferência das NFs. | OPERACIONAL | — |
| CODFILIALORIG | VARCHAR2(2) | Indica o código da filial origem. | OPERACIONAL | — |
| CODFILIALDEST | VARCHAR2(2) | Indica o código da filial destino. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Indica o número do pedido transferido. | OPERACIONAL | — |
| CODFUNCTRANSF | NUMBER(8,0) | Indica o código do funcionário que efetuou a transferência. | OPERACIONAL | — |
| CODMOTIVO | NUMBER(4,0) | Indica o código do motivo de transferência. | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Nome da máquina na rede que efetuou a transferência. | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código da viagem na SofitView | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Indica a observação da transferência das NFs. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
