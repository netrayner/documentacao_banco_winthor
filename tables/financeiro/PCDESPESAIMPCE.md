# 📊 Tabela: PCDESPESAIMPCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDCONTROLEEMBARQUE | VARCHAR2(20) | Identificação do controle de embarque. | CHAVE PRIMÁRIA (PK) | — |
| CODDESPESA | NUMBER(10,0) | Código da despesa de importação | CHAVE PRIMÁRIA (PK) | — |
| DTVENC | DATE | Data de vencimento do lançamento | CHAVE PRIMÁRIA (PK) | — |
| VALOR | NUMBER(22,6) | Valor da despesa | OPERACIONAL | — |
| VLREALIZADO | NUMBER(22,6) | Valor realizado | OPERACIONAL | — |
| VALE | VARCHAR2(2) | Vale | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Número do lançamento na tabela PCLANC | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número do documento fiscal | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do banco conta vale pendente | OPERACIONAL | — |
| NUMDOCUMENTO | VARCHAR2(20) | Número de documento de despesa importação | OPERACIONAL | — |
| VLDESPESA | NUMBER(18,6) | Valor da despesa em moeda da DI | OPERACIONAL | — |
| VLCOTACAO | NUMBER(14,6) | Cotação da moeda da despesa na DI | OPERACIONAL | — |
| VALORFISCAL | NUMBER(18,6) | Valor fiscal da despesa calculado na DI | OPERACIONAL | — |
| VLCOTACAOCUSTO | NUMBER(14,6) | Cotação custo fiscal | OPERACIONAL | — |
| MOEDAESTRANGEIRA | VARCHAR2(1) | Informa se a despesa é em moeda estrangeira | OPERACIONAL | — |
| CODHIST | NUMBER(10,0) | Código do historico da despesa | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido de compra | OPERACIONAL | — |
| CODMOEDADI | NUMBER(6,0) | Código da moeda estrangeira | OPERACIONAL | — |
| DTCOTACAODI | DATE | Data da cotação moeda estrageira | OPERACIONAL | — |
| CODMOEDACUSTO | NUMBER(6,0) | Código da moeda estrangeira | OPERACIONAL | — |
| DTCOTACAOCUSTO | DATE | Data da cotação moeda estrageira | OPERACIONAL | — |
| FORACONTROLE | VARCHAR2(1) | Feito dentro do controle de embarque | OPERACIONAL | — |
| GERACP | VARCHAR2(1) | Informa se a despesa deve gerar contas a pagar | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código de cobrança da Sefaz | OPERACIONAL | — |
| VALOR_BKP | NUMBER(12,6) | Sem descrição | OPERACIONAL | — |
| VLREALIZADO_BKP | NUMBER(12,6) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
