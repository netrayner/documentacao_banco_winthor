# 📊 Tabela: PCMOVROTACLI

> **Descrição (Oracle):** Tabela irá conter informações diárias da rotina de visita do rca

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTA | NUMBER(13,0) | Código do RCA possuidor das rotas antes a transferência | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do rca | OPERACIONAL | — |
| DIASEMANA | VARCHAR2(10) | Dia da semana | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| SEQUENCIA | NUMBER(4,0) | Sequência da visita | OPERACIONAL | — |
| PERIODICIDADE | VARCHAR2(10) | Periodicidade da visita | OPERACIONAL | — |
| NUMSEMANA | NUMBER(4,0) | Número referente ao dia da semana | OPERACIONAL | — |
| VLMETAVENDA | NUMBER(14,2) | Valor da meta de venda | OPERACIONAL | — |
| OBS | VARCHAR2(60) | Observação do vendedor | OPERACIONAL | — |
| CICLOVISITA | NUMBER(4,0) | Ciclo de visita | OPERACIONAL | — |
| HORAVISITA | NUMBER(2,0) | Hora da visita | OPERACIONAL | — |
| MINUTOVISITA | NUMBER(2,0) | Minuto da visita | OPERACIONAL | — |
| SEQ1 | NUMBER(4,0) | Sequencia semana e quinzenal | OPERACIONAL | — |
| SEQ2 | NUMBER(4,0) | Sequencia semana e quinzenal | OPERACIONAL | — |
| SEQ3 | NUMBER(4,0) | Código do dia da semna | OPERACIONAL | — |
| DATAREF | DATE | Data de referência | OPERACIONAL | — |
| NUMZONA | NUMBER(4,0) | Número da zona | OPERACIONAL | — |
| DTFINAL | DATE | Data incial | OPERACIONAL | — |
| DTINICIO | DATE | Data final | OPERACIONAL | — |
| DTVISITAPROG | DATE | Data original programada para a visita | OPERACIONAL | — |
| DTPROXVISITA | DATE | Data para qual foi reagendada a visita | OPERACIONAL | — |
| DTJUSTIFIC | DATE | Data da justificativa de não visita / venda | OPERACIONAL | — |
| DTPEDIDO | DATE | Data do último pedido do cliente | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento do registro de rotas. | OPERACIONAL | — |
| DTULTVISITAPREV | DATE | Recebe o valor do campo DTPROXVISITA antes da alteração | OPERACIONAL | — |
| TIPOVISITA | VARCHAR2(1) | Recebe uma lista de valores: | OPERACIONAL | — |
| CODVISITA | NUMBER(10,0) | Recebe o mesmo valor do campo CODVISITA da tabela PCVISITA | OPERACIONAL | — |
| QTPEDIDO | NUMBER(2,0) | Registra a quantidade de vendas realizadas em uma mesma data | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
