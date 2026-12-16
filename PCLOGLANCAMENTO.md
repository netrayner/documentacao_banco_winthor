# 📊 Tabela: PCLOGLANCAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODALTERACAO | NUMBER(10,0) | Indica o código da alteração. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Indica a filial do lançamento. | OPERACIONAL | — |
| NUMTRANSLANCTO | NUMBER(38,0) | Indica o código da transação. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Indica o tipo de alteração. | OPERACIONAL | — |
| USUARIO | VARCHAR2(50) | Indica o usuário do Winthor. | OPERACIONAL | — |
| NUMLANCTO | NUMBER(38,0) | Indica o número do lançamento. | OPERACIONAL | — |
| DTHREXCLUSAO | DATE | Indica a data e hora de exclusão. | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Indica a sequência do lançamento. | OPERACIONAL | — |
| DTHRALTERACAO | DATE | Indica a data e hora alteração. | OPERACIONAL | — |
| MES | NUMBER(2,0) | Indica o mês do lançamento. | OPERACIONAL | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Indica o código reduzido anterior. | OPERACIONAL | — |
| VALOR | NUMBER(22,2) | Indica o valor. | OPERACIONAL | — |
| NATUREZA | VARCHAR2(1) | Indica a natureza. | OPERACIONAL | — |
| CODHISTORICO | NUMBER(4,0) | Indica o código do histórico. | OPERACIONAL | — |
| HISTORICO_COMPL | VARCHAR2(200) | Indica o histórico complementar. | OPERACIONAL | — |
| DOCUMENTO | VARCHAR2(60) | Indica o documento. | OPERACIONAL | — |
| LOTE | VARCHAR2(38) | Indica o número do lote . | OPERACIONAL | — |
| DTLANC | DATE | Indica a data do lançamento contábil. | OPERACIONAL | — |
| TIPOLANCTO | VARCHAR2(1) | Indica o tipo de lançamento. | OPERACIONAL | — |
| CODREGRAINTEGRACAO | NUMBER(10,0) | Indica o código da regra de integração. | OPERACIONAL | — |
| MAQUINA | VARCHAR2(64) | Máquina que excluiu | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(64) | Programa que excluiu | OPERACIONAL | — |
| USUARIOREDE | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano do lançamento | OPERACIONAL | — |
| CODFILIALIMPORT | VARCHAR2(2) | Filial de Importação pela 2123. Lançamentos Contábeis. | OPERACIONAL | — |
| CODFUNCALTERACAO | NUMBER(8,0) | Código funcionário | OPERACIONAL | — |
| CODFUNCINTEGRACAO | NUMBER(8,0) | Cód. Funcionário integração. | OPERACIONAL | — |
| CODGRUPOBEM | NUMBER(6,0) | Campo usando para rastrear o código do grupo do bem, ativo imobilizado. | OPERACIONAL | — |
| CODLOGINTEGRACAO | NUMBER(38,0) | Código log integração | OPERACIONAL | — |
| CODPARCEIRO | NUMBER(8,0) | Código do parceiro que foi feito o lançamento financeiro | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Código do plano de contas | OPERACIONAL | — |
| COMPORFCONT | VARCHAR2(2) | Lançamento compõe FCONT. | OPERACIONAL | — |
| CONCILIADO | VARCHAR2(1) | Indica se o lançamento esta ou não conciliado. | OPERACIONAL | — |
| DATAINTEGRACAO | DATE | Data integração. | OPERACIONAL | — |
| ENCERRADO | CHAR(1) | Indica se esta encerrado | OPERACIONAL | — |
| EXCLUIDO | CHAR(1) | Indica se esta excluido | OPERACIONAL | — |
| LOTEIMPORTACAO | NUMBER(10,0) | Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL | OPERACIONAL | — |
| LOTEINTEGRACAO | NUMBER(22,0) | Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL | OPERACIONAL | — |
| MULTIFILIAL | VARCHAR2(1) | Lançamento em multi-filiais. | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(2) | Tipo do parceiro que foi feito o lançamento financeiro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
