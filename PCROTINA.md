# 📊 Tabela: PCROTINA

### Estrutura de Colunas e Restrições

  Tabela                    Coluna   Tipo/Tamanho                                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCROTINA                    CODIGO    NUMBER(6,0)                                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCROTINA                NOMEROTINA   VARCHAR2(40)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                      ACAO  VARCHAR2(250)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                     AJUDA VARCHAR2(1000)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                 CODMODULO    NUMBER(4,0)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA              CODSUBMODULO    NUMBER(4,0)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                       LOG    VARCHAR2(1)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                    NUMSEQ    NUMBER(4,0)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                     NIVEL    NUMBER(2,0)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                    STATUS    VARCHAR2(1)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA              NUMULTVERSAO    NUMBER(4,2)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA               DTULTVERSAO           DATE                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                EXIBIRMENU    VARCHAR2(1)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA              QTUTILIZACAO   NUMBER(10,0)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA           DTULTUTILIZACAO           DATE                                                                Sem descrição            OPERACIONAL                        —
PCROTINA           DTPRIUTILIZACAO           DATE                                                                Sem descrição            OPERACIONAL                        —
PCROTINA            CODFUNCULTUTIL    NUMBER(8,0)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                   DATAEXE           DATE                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                   AUTMENU   NUMBER(10,0)                                                                Sem descrição            OPERACIONAL                        —
PCROTINA            VERSAOCOMPLETA   VARCHAR2(20) Indica a versão da rotina.|Campo do tipo caracter, de tamanho 20.             OPERACIONAL                        —
PCROTINA UTILIZACONTROLEBIOMETRICO    VARCHAR2(1)                              Indica a utiliza controle biometrico.            OPERACIONAL                        —
PCROTINA                      FIID   VARCHAR2(50)                          Identificação da rotina no FLUIG Identity            OPERACIONAL                        —
PCROTINA              VERSAOEXEANT   VARCHAR2(20)                                         Versão anterior da rotina.            OPERACIONAL                        —
PCROTINA            VERSAOEXEATUAL   VARCHAR2(20)                                             Versão atual da rotina            OPERACIONAL                        —
PCROTINA               HASHCODEMD5   VARCHAR2(32)                      Hashcode MD5 gerado na atualização da rotina.            OPERACIONAL                        —
PCROTINA                 ROTINAWEB    VARCHAR2(1)         Define se a rotina será web ou será aberta no menu desktop            OPERACIONAL                        —
PCROTINA                    ROTINA   VARCHAR2(45)               Nome da rotina sem extensão que está sendo executado            OPERACIONAL                        —
PCROTINA         DATASINCRONIZACAO           DATE             Data e hora da sincronização com a central de controle            OPERACIONAL                        —
PCROTINA                DTMXSALTER           DATE                                                                Sem descrição            OPERACIONAL                        —
PCROTINA                 DESCRICAO  VARCHAR2(150)                                                Descrição da rotina            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*