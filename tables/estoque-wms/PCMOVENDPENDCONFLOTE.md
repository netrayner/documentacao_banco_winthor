# 📊 Tabela: PCMOVENDPENDCONFLOTE

> **Descrição (Oracle):** Tabela para tratar a conferência feita em produtos que controlam lote (PCMOVENDPENDCONFLOTE)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Filial daoperação. | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | Ordem de serviço. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote. | OPERACIONAL | — |
| QT | NUMBER(20,8) | Quantidade do lote. | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | CODIGO OPERAÇÃO | OPERACIONAL | — |
| TIPOOS | NUMBER(4,0) | TIPO DA OS | OPERACIONAL | — |
| QTPECAS | NUMBER(20,8) | Quantidade de peças informada para peso variável | OPERACIONAL | — |
| QTORIG | NUMBER(20,8) | Quantidade original | OPERACIONAL | — |
| CODENDERECO | NUMBER(10,0) | Código do Endereço | OPERACIONAL | — |
| DESDOBRADO | CHAR(1) | Desdobramento | OPERACIONAL | — |
| INDUCAOFINALIZADA | CHAR(1) | Indentifica se a indução de lote já está finalizada | OPERACIONAL | — |
| DTVAL | DATE | Data de validade usada para produtos que controlam validade na PK | OPERACIONAL | — |
| DTENTRADA | DATE | Data de entrada dos endereços | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
