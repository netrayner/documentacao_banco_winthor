# 📊 Tabela: PCTRANSPORTECALCULONOTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCALCULO | NUMBER(10,0) | Código do cálculo | CHAVE PRIMÁRIA (PK) | [PCTRANSPORTECALCULO](PCTRANSPORTECALCULO.md) |
| NUMTRANSVENDA | NUMBER(10,0) | Numero da transação de vendas | CHAVE PRIMÁRIA (PK) | — |
| VLFRETE | NUMBER(22,6) | Valor do frete | OPERACIONAL | — |
| VLMINIMO | NUMBER(22,6) | Valor míinimo do frete | OPERACIONAL | — |
| VLTAS | NUMBER(22,6) | Valor TAS | OPERACIONAL | — |
| VLICMS | NUMBER(22,6) | Valor do ICMS | OPERACIONAL | — |
| VLGRIS | NUMBER(22,6) | Valor do GRIS | OPERACIONAL | — |
| VLSEGURO | NUMBER(22,6) | Valor do seguro | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(22,6) | Valor do pedágio | OPERACIONAL | — |
| VLTDE | NUMBER(22,6) | Valor TDE | OPERACIONAL | — |
| VLADV | NUMBER(22,6) | Valor ADV | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(1) | Tipo do documento utilizado no calculo: Nota fiscal venda, Nota fiscald e devolução ou pedido de venda | CHAVE PRIMÁRIA (PK) | — |
| CODROTINA | NUMBER(6,0) | Código da rotina que gerou o registro | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota fiscal | OPERACIONAL | — |
| NUMCAR | NUMBER(10,0) | Número do carregamento | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
