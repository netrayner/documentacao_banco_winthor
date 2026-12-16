# 📊 Tabela: PCITEMSOLICITACAOMATERIAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMEROSOLICITACAO | NUMBER(10,0) | Número da Solicitação a que pertence | OPERACIONAL | — |
| CODPRODUTO | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| QUANTIDADE | NUMBER(6,0) | Quantidade | OPERACIONAL | — |
| QTDEATENDIDA | NUMBER(14,8) | Quantidade de itens atendidos | OPERACIONAL | — |
| QTDEREJEITADA | NUMBER(14,8) | Quantidade de itens rejeitados | OPERACIONAL | — |
| QTDECOTACAO | NUMBER(14,8) | Quantidade de itens para cotação | OPERACIONAL | — |
| MOTIVOREJEICAOITEM | VARCHAR2(2000) | Motivo da rejeição do item | OPERACIONAL | — |
| STATUSITEM | VARCHAR2(2) | Status do item | OPERACIONAL | — |
| DATAATENDIMENTOITEM | DATE | Data do Atendimento do Item | OPERACIONAL | — |
| CODFUNCATENDIMENTOITEM | NUMBER(6,0) | Código do Funcionário do Atendimento do item | OPERACIONAL | — |
| DATAACEITE | DATE | Data aceite dos itens da solicitação | OPERACIONAL | — |
| CODFUNCACEITEITENS | NUMBER(6,0) | Código do funcionário do aceite dos itens. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial de atendimento do item. | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Codigo da conta | OPERACIONAL | — |
| DTCANCEL | DATE | Data do cancelamento | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Código do funcionário que cancelou o item | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Número do lançamento do contas a pagar | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
