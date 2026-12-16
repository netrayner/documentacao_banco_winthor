# 📊 Tabela: PCMOVIMENTOPDV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMMOVIMENTOPDV | NUMBER(10,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | Número do Caixa | CHAVE PRIMÁRIA (PK) | — |
| DTABERTURA | DATE | Data de abertura | OPERACIONAL | — |
| DTMOVIMENTO | DATE | Data do movimento | OPERACIONAL | — |
| CODFUNCABERTURA | NUMBER(8,0) | Código do funcionário que realizou a abertura | OPERACIONAL | — |
| DTFECHAMENTO | DATE | Data do fechamento | OPERACIONAL | — |
| CODFUNCFECHAMENTO | NUMBER(8,0) | Código do funcionário que realizou o fechamento | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Define se foi exportado ou não | OPERACIONAL | — |
| OFERTATERCEIROSPROCESSADA | VARCHAR2(1) | Indica se teve oferta foi procssada pelo motor | OPERACIONAL | — |
| QTVENDAS | NUMBER(10,0) | Quantidade de Vendas realizadas no movimento | OPERACIONAL | — |
| QTCANCELAMENTO | NUMBER(10,0) | Quantidade de Cancelamentos realizados no movimento | OPERACIONAL | — |
| VLTOTALVENDAS | NUMBER(10,2) | Valor total das vendas realizadas no movimento | OPERACIONAL | — |
| MOVIMENTOCONSISTENTE | VARCHAR2(1) | Indica se todas as transações do movimento foram inseridas no Winthor | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(3) | Código da filial que o caixa do movimento pertence | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
