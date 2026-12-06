# 📊 Tabela: PCCORREN

### Estrutura de Colunas e Restrições

  Tabela                      Coluna Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCORREN                      RECNUM  NUMBER(8,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                   CODFILIAL  VARCHAR2(2)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                      DTLANC         DATE                                         Sem descrição            OPERACIONAL                        —
PCCORREN                     CODFUNC  NUMBER(8,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                   HISTORICO VARCHAR2(40)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                    TIPOLANC  VARCHAR2(1)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                       VALOR NUMBER(14,2)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                      NUMDOC NUMBER(12,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                     CODHIST  NUMBER(4,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                  HISTORICO2 VARCHAR2(40)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                      DTVENC         DATE                                         Sem descrição            OPERACIONAL                        —
PCCORREN                     NUMVALE NUMBER(12,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                    TIPOFUNC  VARCHAR2(1)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                    CODEMITE  NUMBER(8,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                    DTTRANSF         DATE                                         Sem descrição            OPERACIONAL                        —
PCCORREN                 CODFUNCORIG  NUMBER(8,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                CODEMITEORIG  NUMBER(8,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                    COBJUROS  VARCHAR2(1)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                    CODBANCO  NUMBER(4,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                    NUMTRANS NUMBER(10,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                        HORA  NUMBER(2,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                      MINUTO  NUMBER(2,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                  DTVENCORIG         DATE                                         Sem descrição            OPERACIONAL                        —
PCCORREN              CODFUNCPRORROG  NUMBER(8,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                      INDICE  VARCHAR2(1)                                         Sem descrição            OPERACIONAL                        —
PCCORREN           NUMTRANSENTDEVCLI NUMBER(10,0)                                         Sem descrição            OPERACIONAL                        —
PCCORREN                       DTDOC         DATE                                         Sem descrição            OPERACIONAL                        —
PCCORREN                   CODROTINA  NUMBER(6,0)          Indica a rotina geradora do Vale.             OPERACIONAL                        —
PCCORREN                 DTBAIXAVALE         DATE                       Data de baixa do vale            OPERACIONAL                        —
PCCORREN                 CODFUNBAIXA NUMBER(10,0)  Código do funcionário que realizou a baixa            OPERACIONAL                        —
PCCORREN               NUMTRANSBAIXA NUMBER(10,0)               Número de transação de baixa.            OPERACIONAL                        —
PCCORREN CONSIDERABASECALCULOIMPOSTO  VARCHAR2(1) Considerar na Base de Cálculo dos Impostos.            OPERACIONAL                        —
PCCORREN            ORIGEMLANCAMENTO  VARCHAR2(2)               Origem do lançamento do vale.            OPERACIONAL                        —
PCCORREN               VALEEXPORTADO  VARCHAR2(1)      Vale exportado para folha de pagamento            OPERACIONAL                        —
PCCORREN                CODIGOCOMRCA NUMBER(14,0)      Campo de ligação com a tabela PCCOMRCA            OPERACIONAL                        —
PCCORREN               CODIGOCOMFUNC NUMBER(14,0)           Número da comissao do funcionario            OPERACIONAL                        —
PCCORREN               DTPAGCOMISSAO         DATE               Fechamento de comissão do RCA            OPERACIONAL                        —
PCCORREN             DTPAGCOMISSAOOP         DATE          Fechamento de comissão do Operador            OPERACIONAL                        —
PCCORREN                  DTMXSALTER         DATE                                         Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*