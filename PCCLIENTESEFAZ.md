# 📊 Tabela: PCCLIENTESEFAZ

### Estrutura de Colunas e Restrições

        Tabela       Coluna   Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCLIENTESEFAZ         DATA           DATE                       Data da consulta realizada            OPERACIONAL                        —
PCCLIENTESEFAZ       CODCLI   NUMBER(10,0)                                Código do cliente            OPERACIONAL                        —
PCCLIENTESEFAZ       NUMPED   NUMBER(10,0)                                 Número do pedido            OPERACIONAL                        —
PCCLIENTESEFAZ   CODRETORNO   NUMBER(10,0)                       Código de retorno do Sefaz            OPERACIONAL                        —
PCCLIENTESEFAZ ATIVONOSEFAZ        CHAR(1)           Estava ativo ou não no ato da consulta            OPERACIONAL                        —
PCCLIENTESEFAZ       MOTIVO VARCHAR2(1000)           Motivo do bloqueio do cliente no Sefaz            OPERACIONAL                        —
PCCLIENTESEFAZ   CODUSUARIO   NUMBER(10,0) Código do usuário que validou o cliente no Sefaz            OPERACIONAL                        —
PCCLIENTESEFAZ     PROGRAMA   VARCHAR2(40)         Nome do programa que realizou a consulta            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*