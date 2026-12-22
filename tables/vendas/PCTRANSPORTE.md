# 📊 Tabela: PCTRANSPORTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODTRANSPORTE | NUMBER(6,0) | Código do lançamento | CHAVE PRIMÁRIA (PK) | — |
| CODTRANSPORTADORA | NUMBER(6,0) | Código da transportadora cadastrado na rotina 202 - Fornecedor | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](../core/PCFORNEC.md) |
| TIPOTRANSPORTE | VARCHAR2(1) | Tipo do transporte: Áreo, ferroviário, fluvial, marítimo e rodoviário | OPERACIONAL | — |
| DTVIGENCIAINICIO | DATE | Data inicial da virgência | OPERACIONAL | — |
| DTVIGENCIAFINAL | DATE | Data final da virgência | OPERACIONAL | — |
| VLDIVERSOS | NUMBER(22,6) | Valor diversos | OPERACIONAL | — |
| QTPEDAGIO | NUMBER(4,0) | Quantidade de pedágios | OPERACIONAL | — |
| PERCSEGURO | NUMBER(22,6) | Percentual do seguro | OPERACIONAL | — |
| PERCFRETE | NUMBER(22,6) | Percentual do seguro | OPERACIONAL | — |
| VLTDE | NUMBER(22,6) | Valor TDE | OPERACIONAL | — |
| VLPALETE | NUMBER(22,6) | Valor do palete | OPERACIONAL | — |
| VLTAS | NUMBER(22,6) | Valor TAS | OPERACIONAL | — |
| VLDESPACHO | NUMBER(22,6) | Valor de despacho | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(200) | Observação diversas | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu o registro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário de alteração | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão do registros | OPERACIONAL | — |
| CODUSUARIOEXC | NUMBER(8,0) | Código do usuário de exclusão | OPERACIONAL | — |
| VLPEDAGIO | NUMBER(22,6) | Valor do pedágio | OPERACIONAL | — |
| FAIXAPEDAGIOKG | NUMBER(22,6) | Faixa de pedágio por KG | OPERACIONAL | — |
| NOMETRANSPORTE | VARCHAR2(40) | Nome da figura de frete | OPERACIONAL | — |
| ROTINA | VARCHAR2(9) | Rotina que fez a inclusão do registro da figura de frete | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
