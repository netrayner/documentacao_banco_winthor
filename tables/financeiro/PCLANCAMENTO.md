# 📊 Tabela: PCLANCAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSLANCTO | NUMBER(38,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMLANCTO | NUMBER(38,0) | Sem descrição | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| MES | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| DTLANC | DATE | Sem descrição | OPERACIONAL | — |
| NATUREZA | CHAR(1) | Sem descrição | OPERACIONAL | — |
| DOCUMENTO | VARCHAR2(60) | Descricao coluna DOCUMENTO | OPERACIONAL | — |
| LOTE | VARCHAR2(5) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(22,2) | Sem descrição | OPERACIONAL | — |
| CODHISTORICO | NUMBER(4,0) | Indica o código do histórico. | OPERACIONAL | — |
| HISTORICO_COMPL | VARCHAR2(240) | Sem descrição | OPERACIONAL | — |
| TIPO_LANCAMENTO | VARCHAR2(2) | Indica o tipo de lançamento realizado. | OPERACIONAL | — |
| EXCLUIDO | CHAR(1) | Sem descrição | OPERACIONAL | — |
| ENCERRADO | CHAR(1) | Sem descrição | OPERACIONAL | — |
| DTHRALTERACAO | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCALTERACAO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODLOGINTEGRACAO | NUMBER(38,0) | Sem descrição | OPERACIONAL | — |
| CODFILIALIMPORT | VARCHAR2(2) | Filial de Importação pela 2123. Lançamentos Contábeis. | OPERACIONAL | — |
| CODREGRAINTEGRACAO | NUMBER(10,0) | Código da Regra originado da integração com a 2130. | OPERACIONAL | — |
| CONCILIADO | VARCHAR2(1) | Indica se o lançamento esta ou não conciliado. | OPERACIONAL | — |
| MULTIFILIAL | VARCHAR2(1) | Lançamento em multi-filiais. | OPERACIONAL | — |
| COMPORFCONT | VARCHAR2(2) | Lançamento compõe FCONT. | OPERACIONAL | — |
| CODFUNCINTEGRACAO | NUMBER(8,0) | Cód. Funcionário integração. | OPERACIONAL | — |
| DATAINTEGRACAO | DATE | Data integração. | OPERACIONAL | — |
| CODPARCEIRO | NUMBER(8,0) | Código do parceiro que foi feito o lançamento financeiro | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(2) | Tipo do parceiro que foi feito o lançamento financeiro | OPERACIONAL | — |
| LOTEINTEGRACAO | NUMBER(22,0) | Campo usando para rastrear um lote de contabilizações feito pela p_ctbcontabilizalancamentos (2130), Este valor vem da SEQ_PCLANCAMENTOLOTEINTEGRACAO | OPERACIONAL | — |
| LOTEIMPORTACAO | NUMBER(10,0) | Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL | OPERACIONAL | — |
| CODGRUPOBEM | NUMBER(6,0) | Campo usando para rastrear o código do grupo do bem, ativo imobilizado. | OPERACIONAL | — |
| ROTINAINSERT | VARCHAR2(100) | Rotina de inserção do registro | OPERACIONAL | — |
| RECALCULOPENDENTE | VARCHAR2(1) | Recálculo de saldo está pendente? | OPERACIONAL | — |
| EXTEMPORANEO | VARCHAR2(1) | Indica se o lançamento é extemporâneo | OPERACIONAL | — |
| DTEXTEMPORANEO | DATE | Data do Lançamento Extemporâneo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
