# 📊 Tabela: PCRATEIOCENTROCUSTOPCLANC3

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido da tabela PCLANC3 | OPERACIONAL | — |
| PREST | VARCHAR2(3) | Prestação do pedido da tabela PCLANC3 | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta gerencial | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor do lançamento | OPERACIONAL | — |
| PERCRATEIO | NUMBER(10,6) | Percentual de rateio do lançamento | OPERACIONAL | — |
| DTLANC | DATE | Data do lançamento | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do centro de custo | OPERACIONAL | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do centro de custo | OPERACIONAL | — |
| ROTINAINSERT | VARCHAR2(100) | Rotina que fez o insert do registro | OPERACIONAL | — |
| ROTINAUPDATE | VARCHAR2(100) | Rotina que fez o update no registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
