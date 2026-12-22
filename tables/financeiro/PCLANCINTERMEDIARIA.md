# 📊 Tabela: PCLANCINTERMEDIARIA

> **Descrição (Oracle):** Tabela de lançamentos intermediários para integração contábil.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código Filial. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSLANCTO | NUMBER(38,0) | Número transação. | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(10,0) | Indica a sequência. | CHAVE PRIMÁRIA (PK) | — |
| DATALANCTO | DATE | Indica a data do lançamento. | OPERACIONAL | — |
| DOCUMENTO | VARCHAR2(60) | Indica o documento. | OPERACIONAL | — |
| CODHISTORICO | NUMBER(4,0) | Indica o código do histórico. | OPERACIONAL | — |
| HISTORICO_COMPL | VARCHAR2(200) | Indica o histórico complementar. | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Indica o código plano de contas. | OPERACIONAL | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Indica o código reduzido PC. | OPERACIONAL | — |
| NATUREZA | VARCHAR2(1) | Indica a natureza de ser C (crédito) ou D (débito). | OPERACIONAL | — |
| VALOR | NUMBER(22,2) | Indica o valor. | OPERACIONAL | — |
| NUMLOTECONT | NUMBER(38,0) | Indica o número do lote. | OPERACIONAL | — |
| CODREGRA | NUMBER(10,0) | Indica o código da regra. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(2) | Indica a operação. | OPERACIONAL | — |
| NUMTRANSOPERACAO | NUMBER(12,0) | Indica o número da operação. | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Indica o status. | OPERACIONAL | — |
| DATAALTERACAO | DATE | Indica a data da alteração. | OPERACIONAL | — |
| USUARIOALTERACAO | VARCHAR2(60) | Indica o usuário da alteração. | OPERACIONAL | — |
| INCONSISTENCIA | VARCHAR2(2) | Indica a inconsistência. | OPERACIONAL | — |
| NUMLANCTOCONTABIL | NUMBER(38,0) | Indica o número lançamento contábil. | OPERACIONAL | — |
| DATAINTEGRACAO | DATE | Indica a data de integração. | OPERACIONAL | — |
| CFOP | NUMBER(8,0) | Indica o CFOP do lançamento. | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Indica o código do banco do lançamento. | OPERACIONAL | — |
| CODMOEDA | VARCHAR2(4) | Indica o código da moeda do lançamento. | OPERACIONAL | — |
| CONTABILIZAR | VARCHAR2(1) | Indica se o lançamento deve ser contabilizado | OPERACIONAL | — |
| NUMTRANSCENTROCUSTO | NUMBER(12,0) | Núm. Trans. Centro custo | OPERACIONAL | — |
| DATAINTEGRACAOAUTO | DATE | Campo mostra a data que o lançamento foi integrado automaticamente. | OPERACIONAL | — |
| CODPARCEIRO | NUMBER(8,0) | Código do parceiro que foi feito o lançamento financeiro | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(2) | Tipo do parceiro que foi feito o lançamento financeiro | OPERACIONAL | — |
| CODGRUPOBEM | NUMBER(6,0) | Campo usando para rastrear o código do grupo do bem, ativo imobilizado. | OPERACIONAL | — |
| CHAVEGESTAO | NUMBER(18,0) | Chave principal gestão | OPERACIONAL | — |
| CHAVEGESTAOAUX | VARCHAR2(20) | Chave secundaria gestão | OPERACIONAL | — |
| FORMULA | VARCHAR2(1000) | Formula utilizada na contabilização | OPERACIONAL | — |
| CONTA | VARCHAR2(50) | Conta prametrizada na contabilização | OPERACIONAL | — |
| NUMTRANSPCLANCAMENTO | NUMBER(38,0) | Chave da PCLANCAMENTO | OPERACIONAL | — |
| TABELAGESTAO | VARCHAR2(50) | Nome da tabela da gestão | OPERACIONAL | — |
| TIPOMOVIMENTACAO | VARCHAR2(100) | Tipo da movimentação da gestão | OPERACIONAL | — |
| REGRATOTALIZA | VARCHAR2(2) | Totalizador de regras | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
