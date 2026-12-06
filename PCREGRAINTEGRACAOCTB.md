# 📊 Tabela: PCREGRAINTEGRACAOCTB

### Estrutura de Colunas e Restrições

              Tabela          Coluna   Tipo/Tamanho                                                                                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREGRAINTEGRACAOCTB        CODREGRA   NUMBER(38,0)                                                                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCREGRAINTEGRACAOCTB    TIPOOPERACAO        CHAR(2)                                                                                                                                               Sem descrição            OPERACIONAL                        —
PCREGRAINTEGRACAOCTB       DESCRICAO  VARCHAR2(200)                                                                                                                                               Sem descrição            OPERACIONAL                        —
PCREGRAINTEGRACAOCTB   CODPLANOCONTA    NUMBER(5,0)                                                                                                                                               Sem descrição            OPERACIONAL                        —
PCREGRAINTEGRACAOCTB  CODREDUZIDO_DB   VARCHAR2(12)                                                                                                                                               Sem descrição            OPERACIONAL                        —
PCREGRAINTEGRACAOCTB  CODREDUZIDO_CR   VARCHAR2(12)                                                                                                                                               Sem descrição            OPERACIONAL                        —
PCREGRAINTEGRACAOCTB    CODHISTORICO    NUMBER(3,0)                                                                                                                                               Sem descrição            OPERACIONAL                        —
PCREGRAINTEGRACAOCTB HISTORICO_COMPL  VARCHAR2(200)                                                                                                                                               Sem descrição            OPERACIONAL                        —
PCREGRAINTEGRACAOCTB       SCRIPTSQL VARCHAR2(4000)                                                                                                                                               Sem descrição            OPERACIONAL                        —
PCREGRAINTEGRACAOCTB  TIPOINTEGRACAO    VARCHAR2(2)                                                                                         Identifica o tipo da integração: Analítica ou Sintética.             OPERACIONAL                        —
PCREGRAINTEGRACAOCTB       CODFILIAL    VARCHAR2(2)                                                                                                                       Indica o código da filial.             OPERACIONAL                        —
PCREGRAINTEGRACAOCTB      REGRAATIVA    VARCHAR2(1)                                                                                                                 Regra está ativa para integração.            OPERACIONAL                        —
PCREGRAINTEGRACAOCTB DESTINORATEIOCC    VARCHAR2(1) Integração e destino do rateio do centro de custo. 'D'=Integrar na conta débito; 'C'=Integrar na conta débito; 'N'=Não integrar o centro de custo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*