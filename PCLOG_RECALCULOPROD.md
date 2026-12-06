# 📊 Tabela: PCLOG_RECALCULOPROD

### Estrutura de Colunas e Restrições

             Tabela        Coluna Tipo/Tamanho                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOG_RECALCULOPROD     CODFILIAL  VARCHAR2(2)                               Código da filial para recalculo            OPERACIONAL                        —
PCLOG_RECALCULOPROD       CODPROD  NUMBER(6,0)                           Código do produto a ser recalculado            OPERACIONAL                        —
PCLOG_RECALCULOPROD         DTLOG         DATE                 Data da inserção do registro na tabela de log            OPERACIONAL                        —
PCLOG_RECALCULOPROD   DTRECALCULO         DATE                 Data em que o registro foi incluído na tabela            OPERACIONAL                        —
PCLOG_RECALCULOPROD    DTINCLUSAO         DATE Data em que o registro foi incluido na tabela PCRECALCULOPROD            OPERACIONAL                        —
PCLOG_RECALCULOPROD NUMTRANSVENDA NUMBER(10,0)                                  Número da transação de venda            OPERACIONAL                        —
PCLOG_RECALCULOPROD            QT NUMBER(20,6)                                            Quantidade do item            OPERACIONAL                        —
PCLOG_RECALCULOPROD  TIPOREGISTRO  VARCHAR2(1)                                     Tipo de registro de venda            OPERACIONAL                        —
PCLOG_RECALCULOPROD ATUALIZADO507  VARCHAR2(1)              Indica se o registro já foi recalculado pela 507            OPERACIONAL                        —
PCLOG_RECALCULOPROD      DTDELETE         DATE         Data da remoção do registro da tabela PCRECALCULOPROD            OPERACIONAL                        —
PCLOG_RECALCULOPROD      PROGRAMA VARCHAR2(64)                             Aplicação que executou a operação            OPERACIONAL                        —
PCLOG_RECALCULOPROD       MAQUINA VARCHAR2(64)                               Estação que executou a operação            OPERACIONAL                        —
PCLOG_RECALCULOPROD       USUARIO VARCHAR2(64)                               Usuário que executou a operação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*