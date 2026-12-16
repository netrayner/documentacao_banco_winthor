# 📊 Tabela: PCANALISEDOESTOQUE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPOMOVIMENTACAO | VARCHAR2(100) | Indica o tipo de analise feita no estoque "GERENCIAL" ou "CONTABIL". | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Indica o código do produto que teve o estoque analisado | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial que teve o estoque analisado. | OPERACIONAL | — |
| DTANTERIOR | DATE | Indica a data usada como ponto de partida para analise do estoque no período. | OPERACIONAL | — |
| QTANTERIOR | NUMBER(18,6) | Indica a quantidade usada como saldo inicial do estoque para fazer a analisado. | OPERACIONAL | — |
| QTMOVIMETADA | NUMBER(18,6) | Indica a quantidade movimentada no perído analisado. | OPERACIONAL | — |
| QTESTOQUEATUAL | NUMBER(18,6) | Indica a quantidade de estoque existente na tabela PCEST no nomento que a analise foi finalizada. | OPERACIONAL | — |
| QTCORRETA | NUMBER(18,6) | Indica a quantidade que deveria esta na tabela PCEST com base no saldo inicial e movimentações do período analisado. | OPERACIONAL | — |
| QTDIF | NUMBER(18,6) | Indica a quantidade que representa a diferênça entre o estoque calculado e o estoque atual (QTCORRETA - QTESTOQUEATUAL) | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(2000) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
