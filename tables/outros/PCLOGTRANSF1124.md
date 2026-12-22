# 📊 Tabela: PCLOGTRANSF1124

> **Descrição (Oracle):** Log de transferências e cancelamento de transferências da rotina 1124.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTTRANSF | DATE | Data da transação (DD/MM/AAAA). | OPERACIONAL | — |
| OPERACAO | VARCHAR2(2) | Tipo da operação de transferência (EF - Entre filiais / OP - Operador logístico / DF - Deposito fechado). | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transação de entrada usado para carregar os itens. | OPERACIONAL | — |
| CODFILIALORIG | VARCHAR2(2) | Código da filial de origem. | OPERACIONAL | — |
| NUMTRANSVENDATRANSF | NUMBER(10,0) | Número da transação de saída gerado. | OPERACIONAL | — |
| CODFILIALDEST | VARCHAR2(2) | Código da filial destino. | OPERACIONAL | — |
| NUMTRANSENTTRANSF | NUMBER(10,0) | Número da transação de entrada gerado. | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento da transferência. | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Matricula de quem cancelou a transferência. | OPERACIONAL | — |
| CHAVENFVINCULO | VARCHAR2(45) | Chave NF-e vinculada a transação de entrada usada para carregar os itens. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
