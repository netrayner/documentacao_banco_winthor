# 📊 Tabela: PCPREREQMATCONSUMOI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPREREQUISICAO | NUMBER(8,0) | Número da requisição relacionada | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade requisitada | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Código da operação | OPERACIONAL | — |
| QTREQORIGEM | NUMBER(20,6) | Sempre ficará a quantidade que foi requisitada pela primeira vez. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação. | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | Sem descrição | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código da requisição de material na SofitView | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do depósito onde o estoque esta armazenado na filial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
