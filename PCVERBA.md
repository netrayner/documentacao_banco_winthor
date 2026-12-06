# 📊 Tabela: PCVERBA

### Estrutura de Colunas e Restrições

 Tabela                   Coluna   Tipo/Tamanho                                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVERBA                 NUMVERBA    NUMBER(6,0)                                                                                             Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVERBA                CODFILIAL    VARCHAR2(2)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                CODFORNEC    NUMBER(6,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                DTEMISSAO           DATE                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                     TIPO    VARCHAR2(1)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                FORMAPGTO    VARCHAR2(1)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                  CODEPTO    NUMBER(6,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA               REFERENCIA   VARCHAR2(80)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA              REFERENCIA1   VARCHAR2(80)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                    VALOR   NUMBER(10,2)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                   DTVENC           DATE                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA             TIPOQUITACAO   VARCHAR2(10)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA               DTQUITACAO           DATE                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                  NUMNOTA   NUMBER(10,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                 CODBANCO    NUMBER(4,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                 DINHEIRO    NUMBER(8,2)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                   OUTROS   VARCHAR2(10)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                   NUMPED   NUMBER(10,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                 CODCONTA   NUMBER(10,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                   ORIGEM    VARCHAR2(1)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA             SUPERVFORNEC   VARCHAR2(40)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                REPFORNEC   VARCHAR2(40)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA              RGREPFORNEC   VARCHAR2(30)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA             CPFREPFORNEC   VARCHAR2(30)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                   CODSEC    NUMBER(6,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA               DATAEDICAO           DATE                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA                    VPAGO   NUMBER(10,2)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA          CODFUNCQUITACAO    NUMBER(8,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA         PROGRAMAQUITACAO    NUMBER(5,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA               DTULTPAGTO           DATE                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA     NUMTRANSENTDEVFORNEC   NUMBER(10,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA              NUMTRANSENT   NUMBER(10,0)                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA               DTAPURACAO           DATE                                                 Indica a data de apuração da verba rebaixa CMV.            OPERACIONAL                        —
PCVERBA                 DTCANCEL           DATE                                                      Indica a data de de cancelamento da verba.            OPERACIONAL                        —
PCVERBA             CODTIPOVERBA   NUMBER(10,0)                                                               Indica o código do tipo da verba.            OPERACIONAL                        —
PCVERBA               ROTINALANC    NUMBER(6,0)                                               Indica o número da rotina que alterou o registro.            OPERACIONAL                        —
PCVERBA            CODFUNCCANCEL    NUMBER(8,0)                         Indica a matrícula do funcionário que realizou o cancelamento de verba.            OPERACIONAL                        —
PCVERBA               DTCADASTRO           DATE                                                                     Indica a data de casdastro.            OPERACIONAL                        —
PCVERBA                  NUMVIAS    NUMBER(2,0)                               Número de vezes que foi emitida a autorização aplicação de verba.            OPERACIONAL                        —
PCVERBA           CODGRUPOAVARIA    NUMBER(8,0)                                         Codigo do grupo de avaria a qual a verba esta vinculada            OPERACIONAL                        —
PCVERBA              ORIGEMVERBA   NUMBER(22,0) Campo utilizado para identificar a verba de origem quando ocorrer a transferencia entre filiais            OPERACIONAL                        —
PCVERBA   HISTORICOTRANSFERENCIA VARCHAR2(4000)         Campo utilizado para registrar os históricos das transferências de verbas entre filiais            OPERACIONAL                        —
PCVERBA      MOTIVOTRANSFERENCIA VARCHAR2(4000)                 Campo utilizado para registrar o motivo da transferência da verba entre filiais            OPERACIONAL                        —
PCVERBA        DATATRANSFERENCIA           DATE                   Campo utilizado para registrar a data da transferência da verba entre filiais            OPERACIONAL                        —
PCVERBA  UTILIZAVERBAMULTIFILIAL    VARCHAR2(1)                                                           Indica se a verba utiliza multifilial            OPERACIONAL                        —
PCVERBA             CODCOMPRADOR    NUMBER(8,0)                                                         Campo para gravar o codigo do comprador            OPERACIONAL                        —
PCVERBA CODCONTAFUNDOMULTIFILIAL   NUMBER(10,0)                                        Campo para gravar o codigo da conta do fundo multifilial            OPERACIONAL                        —
PCVERBA ALIMENTAFUNDOMULTIFILIAL    VARCHAR2(1)                                       Campo para gravar o histórico do parâmetro da rotina 202.            OPERACIONAL                        —
PCVERBA        VERBAREBCMVAPURAR    VARCHAR2(1)                                    Campo para gravar se a verba é para rebaixa de cmv a apurar.            OPERACIONAL                        —
PCVERBA       APLICVERBAREBCUSTO    VARCHAR2(1)                                       Campo para gravar o histórico do parâmetro da rotina 202.            OPERACIONAL                        —
PCVERBA       ASSINATURACONTRATO    VARCHAR2(1)                                   Campo aonde grava se o contrato de verba esta assinado ou não            OPERACIONAL                        —
PCVERBA        CODUSURASSINATURA    NUMBER(8,0)                                                        Matricula do usuário que assinou a verba            OPERACIONAL                        —
PCVERBA          DTATUASSINATURA           DATE                                                                     Data da assinatura da verba            OPERACIONAL                        —
PCVERBA     CODUSURDESASSINATURA    NUMBER(8,0)                                                     Matricula do usuário que desassinou a verba            OPERACIONAL                        —
PCVERBA                 CONTRATO           BLOB                                                                                             Sem descrição            OPERACIONAL                        —
PCVERBA           CODFUNCCRIACAO    NUMBER(8,0)                                                        Código do funcionário que criou a verba.            OPERACIONAL                        —
PCVERBA           IDDOCUMENTOTAE    NUMBER(8,0)                                                       Identificador do documento enviado no TAE            OPERACIONAL                        —
PCVERBA         NOMEDOCUMENTOTAE   VARCHAR2(50)                                                         Nome do documento no repositório do TAE            OPERACIONAL                        —
PCVERBA     SITUACAODOCUMENTOTAE   VARCHAR2(30)                                                     Situação do documento no repositório do TAE            OPERACIONAL                        —
PCVERBA       DTSINCRONIZACAOTAE           DATE            Data da última sincronização realizado no TAE para atualizar a situação do documento            OPERACIONAL                        —
PCVERBA  CODSITUACAODOCUMENTOTAE    NUMBER(2,0)                                           Código da situação do documento no repositório do TAE            OPERACIONAL                        —
PCVERBA                 CODMARCA    NUMBER(8,0)                                                Código da marca dos produtos associados a verba.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*