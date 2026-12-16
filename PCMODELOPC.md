# 📊 Tabela: PCMODELOPC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPLANOCONTA | NUMBER(5,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODCONTA_PC | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| NOME_CONTA | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| NATUREZA | CHAR(1) | Sem descrição | OPERACIONAL | — |
| NATUREZAGRUPO | CHAR(1) | Sem descrição | OPERACIONAL | — |
| ULT_CODREDUZIDO | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| RECEBE_LANCTO | CHAR(1) | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Indica se a Conta Contábil é Analítica de Fornecedor, e qual o Fornecedor ela referencia. | OPERACIONAL | — |
| CODCONTAGER | NUMBER(10,0) | Relaciona o plano de contas contábil com o plano de contas gerencial. | OPERACIONAL | — |
| COMPORBALANCO | VARCHAR2(1) | Indica as contas que vão compor o balanco. | OPERACIONAL | — |
| CONTARESULTADO | VARCHAR2(1) | Indica a conta de resultado. | OPERACIONAL | — |
| TIPOCONTA | VARCHAR2(1) | Indica o tipo de conta. | OPERACIONAL | — |
| CODCONTA_SPED | VARCHAR2(20) | Indica o código da conta do plano de contas referencial. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Indica o código do cliente. | OPERACIONAL | — |
| COMPORFCONT | VARCHAR2(1) | Conta compõe FCONT. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(4000) | Observação sobre a utilização da conta. | OPERACIONAL | — |
| CODRCA | NUMBER(10,0) | Código RCA vinculado à conta contábil | OPERACIONAL | — |
| USACENTROCUSTO | VARCHAR2(1) | Determina se a conta usa Centro de Custo | OPERACIONAL | — |
| COMPORDFC | VARCHAR2(1) | Compõe DFC. | OPERACIONAL | — |
| CODCONTA_SPEDECF | VARCHAR2(20) | Indica a conta SPED ECF relacionada àquela conta | OPERACIONAL | — |
| TIPOPLANOCONTAREF | VARCHAR2(2) | Indica o tipo do plano de contas | OPERACIONAL | — |
| CODSPEDI053 | NUMBER(5,0) | Codigo da natureza da subconta | OPERACIONAL | — |
| CODSUBCONTACORRELATADA | VARCHAR2(50) | Codigo da subconta da correlatada | OPERACIONAL | — |
| COMPORLALURLACS | VARCHAR2(1) | Quando 'S' a rotina 2138 usará a conta como filtro na lista de lançamentos e de saldos | OPERACIONAL | — |
| COMPOE_DMPL | VARCHAR2(1) | Define se a conta compôS a DMPL | OPERACIONAL | — |
| COMPOE_DLPA | VARCHAR2(1) | Define se a conta compôS a DLPA | OPERACIONAL | — |
| LOTEIMPORTACAO | NUMBER(10,0) | Campo usando para rastrear um lote de importação feito pela rotina 2127, este valor vem da DFSEQ_IMPCONTABIL | OPERACIONAL | — |
| RECEBE_LANCTO_MANUAL | VARCHAR2(1) | Indica se a Conta Contábil pode receber lançamento manual: (S/N) (obs: é dependente de RECEBE_LANCTO=S) | OPERACIONAL | — |
| USACENTRORECEITA | VARCHAR2(1) | Valida se a conta contabil utiliza ou não centro de receita | OPERACIONAL | — |
| CODREDUZIDO_PC_VINCULADO | VARCHAR2(12) | Conta vínculada ao plano de conta | OPERACIONAL | — |
| CODPLANOCONTA_VINCULADO | NUMBER(5,0) | Código do plano de conta vínculado | OPERACIONAL | — |
| ANO_VINCULADO | NUMBER(4,0) | Rerente ao ano anterior a troca de plano de contas | OPERACIONAL | — |
| COMPOE_LIVRO_CAIXA | VARCHAR2(1) | Indica se a conta compõe o livro caixa | OPERACIONAL | — |
| DATAULTALT | DATE | Indica a data em que foi efetuada a última alteração na conta | OPERACIONAL | — |
| DATAINCLUSAO | DATE | Indica a data em que a conta foi criada no sistema | OPERACIONAL | — |
| CODAGLUTINACAO_ANTERIOR | VARCHAR2(100) | Código referente a identificação da conta no ECD enviado pelo cliente anterior ao Winthor. | OPERACIONAL | — |
| LIVROAUXTIPOA | VARCHAR2(2) | Define se a conta compõe o Livro Auxiliar do Tipo A para a escrituração do tipo R no ECD | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
