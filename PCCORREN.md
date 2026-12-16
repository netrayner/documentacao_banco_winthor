# 📊 Tabela: PCCORREN

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| RECNUM | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DTLANC | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TIPOLANC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| NUMDOC | NUMBER(12,0) | Sem descrição | OPERACIONAL | — |
| CODHIST | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| HISTORICO2 | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| DTVENC | DATE | Sem descrição | OPERACIONAL | — |
| NUMVALE | NUMBER(12,0) | Sem descrição | OPERACIONAL | — |
| TIPOFUNC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODEMITE | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTTRANSF | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCORIG | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODEMITEORIG | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| COBJUROS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NUMTRANS | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| DTVENCORIG | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCPRORROG | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| INDICE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENTDEVCLI | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DTDOC | DATE | Sem descrição | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Indica a rotina geradora do Vale. | OPERACIONAL | — |
| DTBAIXAVALE | DATE | Data de baixa do vale | OPERACIONAL | — |
| CODFUNBAIXA | NUMBER(10,0) | Código do funcionário que realizou a baixa | OPERACIONAL | — |
| NUMTRANSBAIXA | NUMBER(10,0) | Número de transação de baixa. | OPERACIONAL | — |
| CONSIDERABASECALCULOIMPOSTO | VARCHAR2(1) | Considerar na Base de Cálculo dos Impostos. | OPERACIONAL | — |
| ORIGEMLANCAMENTO | VARCHAR2(2) | Origem do lançamento do vale. | OPERACIONAL | — |
| VALEEXPORTADO | VARCHAR2(1) | Vale exportado para folha de pagamento | OPERACIONAL | — |
| CODIGOCOMRCA | NUMBER(14,0) | Campo de ligação com a tabela PCCOMRCA | OPERACIONAL | — |
| CODIGOCOMFUNC | NUMBER(14,0) | Número da comissao do funcionario | OPERACIONAL | — |
| DTPAGCOMISSAO | DATE | Fechamento de comissão do RCA | OPERACIONAL | — |
| DTPAGCOMISSAOOP | DATE | Fechamento de comissão do Operador | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
