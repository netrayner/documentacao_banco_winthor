# 📊 Tabela: PCPRESTACAOCONTADETALHE

### Estrutura de Colunas e Restrições

                 Tabela              Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRESTACAOCONTADETALHE CODPRESTACAODETALHE NUMBER(10,0)   Código Chave Primária da Item Despesa    CHAVE PRIMÁRIA (PK)                        —
PCPRESTACAOCONTADETALHE   NUMPRESTACAOCONTA NUMBER(10,0) Código Chave Extrangeira para Prestação CHAVE ESTRANGEIRA (FK)           PCPRESTACAOCONTA
PCPRESTACAOCONTADETALHE           DTDESPESA         DATE                         Data da Despesa            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE            CODCONTA NUMBER(10,0)       Código Chave Extrangeira da Conta CHAVE ESTRANGEIRA (FK)                    PCCONTA
PCPRESTACAOCONTADETALHE           CODCIDADE  NUMBER(6,0)      Código Chave Extrangeira da Cidade CHAVE ESTRANGEIRA (FK)                   PCCIDADE
PCPRESTACAOCONTADETALHE        DETALHAMENTO VARCHAR2(50)               Descrição do Detalhamento            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE       TIPODOCUMENTO  VARCHAR2(2)                       Tipo de Documento            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE        NUMDOCUMENTO NUMBER(22,0)                     Número do Documento            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE               VALOR NUMBER(12,2)                        Valor da Despesa            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE       STATUSDESPESA  VARCHAR2(2)                       Status da Despesa            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE       CODAPROVADOR1 NUMBER(10,0)               Código Primeiro Aprovador            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE       CODAPROVADOR2 NUMBER(10,0)                Código Segundo Aprovador            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE    STATUSAPROVADOR1  VARCHAR2(1)            Status do Primeiro Aprovador            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE    STATUSAPROVADOR2  VARCHAR2(1)             Status do Segundo Aprovador            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE    MOTIVOAPROVACAO1 VARCHAR2(50)            Motivo do Primeiro Aprovador            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE    MOTIVOAPROVACAO2 VARCHAR2(50)             Motivo do Segundo Aprovador            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE     DTHORAAPROVACAO         DATE                       Data da Aprovação            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE CODUSUARIOALTERACAO NUMBER(10,0)                Código Usuário alteração            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE     DTHORAALTERACAO         DATE                       Data da Alteração            OPERACIONAL                        —
PCPRESTACAOCONTADETALHE              RECNUM NUMBER(10,0)    Código Chave Extrangeira para PCLANC CHAVE ESTRANGEIRA (FK)                     PCLANC

---
*Documentação gerada automaticamente.*