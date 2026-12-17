# 📊 Tabela: PCLOGREGPENDOS

> **Descrição (Oracle):** Tabela de log de registro de pendencias de OS.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPEND | NUMBER(8,0) | Indica código da pendência. | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCREGPEND | NUMBER(8,0) | Indica o código do registrador da pendência. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Indica o número do carregamento. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Indica o número do pedido. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto. | OPERACIONAL | — |
| QT | NUMBER(20,6) | Indica a quantidade. | OPERACIONAL | — |
| QTSEPARADA | NUMBER(20,6) | Indica a quantidade separada. | OPERACIONAL | — |
| QTPEND | NUMBER(20,6) | Indica o quantidade pendente. | OPERACIONAL | — |
| CODFUNCPEND | NUMBER(8,0) | Indica o código do conferente da pendência. | OPERACIONAL | — |
| DTREGPEND | DATE | Indica a data de registro da pendência. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Indica o observação do registro | OPERACIONAL | — |
| NUMOS | NUMBER(15,0) | Indica o número da OS. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Indica o status da OS. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
