# 📊 Tabela: PCLOGINTEGRACAOWMS

> **Descrição (Oracle):** Tabela que armazena o LOG da integração com o WMS.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data e hora de integração. | OPERACIONAL | — |
| INTEGRACAO | NUMBER(4,0) | Integração efetuada.. | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula que efetuou a integração. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial que efetuou a integração. | OPERACIONAL | — |
| NUMPEDIDO | NUMBER(10,0) | Número do pedido integrado. | OPERACIONAL | — |
| NUMNOTASAIDA | NUMBER(10,0) | Nota de saída integrada. | OPERACIONAL | — |
| NUMNOTAENTRADA | NUMBER(10,0) | Nota de entrada integrada. | OPERACIONAL | — |
| STATUS | VARCHAR2(50) | Status da integração. | OPERACIONAL | — |
| COMENTARIO | VARCHAR2(500) | Comentário da integração. | OPERACIONAL | — |
| PROCESSAMENTO | VARCHAR2(20) | Tipo de processamento da integração: Exportação, Importação. | OPERACIONAL | — |
| CODINTEGRACAO | NUMBER(10,0) | Sequência da integração numérica. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto na integração do produto. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
