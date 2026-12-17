# 📊 Tabela: PCMOVSALDORCA

> **Descrição (Oracle):** Tabela armazenar as movimentações que geraram alterações no saldo do conta corrente RCAs. Ela será utilizada somente se o parâmetro em [Venda - C], (PCCONSUM.USASALDOCONTACORRENTEDESCFIN) estiver marcado.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUR | NUMBER(6,0) | Código do RCA. \|Campo do tipo numérico, de tamanho 6, sem casas decimais. | OPERACIONAL | — |
| VLSALDO | NUMBER(12,6) | Valor do saldo atual do RCA. \|Campo do tipo numérico, de tamanho 12, com 6 decimais. | OPERACIONAL | — |
| VLSALDOANT | NUMBER(12,6) | Valor do saldo anterior a última atualização. \|Campo do tipo numérico, de tamanho 12, com 6 decimais. | OPERACIONAL | — |
| DATA | DATE | Data e hora da movimentação do Saldo. \|Campo do tipo data. | OPERACIONAL | — |
| CODFUNC | NUMBER(6,0) | Código do funcionário que realizou a movimentação. \|Campo do tipo numérico, de tamanho 6, sem decimais. | OPERACIONAL | — |
| ROTINA | NUMBER(6,0) | Código da rotina que gerou a movimentação. \|Campo do tipo numérico, de tamanho 6, sem decimais. | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Indica se é uma operação de Crédito (valor "D") ou de Débito (valor "C"). É assim mesmo, invertido. \|Campo do tipo caracter, de tamanho 1. | OPERACIONAL | — |
| VALOR | NUMBER(12,6) | Valor da movimentação gerada. \|Campo do tipo numérico, de tamanho 12, com 6 decimais. | OPERACIONAL | — |
| HISTORICO | VARCHAR2(60) | Histórico referente à alteração do Saldo. \|Campo do tipo caracter, de tamanho 60. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de saída que gerou a movimentação. | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada que gerou a movimentação. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Indica número do pedido. | OPERACIONAL | — |
| VLRESERVA | NUMBER(18,6) | Valor da reserva. | OPERACIONAL | — |
| PERCSALDORESERVA | NUMBER(5,2) | Percentual saldo reserva. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
