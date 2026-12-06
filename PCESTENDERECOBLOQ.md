# 📊 Tabela: PCESTENDERECOBLOQ

### Estrutura de Colunas e Restrições

           Tabela      Coluna Tipo/Tamanho                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTENDERECOBLOQ   CODROTINA  NUMBER(5,0)                                 CÓDIGO DA ROTINA DE INSERT            OPERACIONAL                        —
PCESTENDERECOBLOQ        DATA         DATE               DATA E HORA DE ENTRADA DE INSERT DO REGISTRO            OPERACIONAL                        —
PCESTENDERECOBLOQ     DATAALT         DATE                       DATA E HORA DE ALTERAÇÃO DO REGISTRO            OPERACIONAL                        —
PCESTENDERECOBLOQ     CODPROD  NUMBER(6,0)                                          CÓDIGO DO PRODUTO            OPERACIONAL                        —
PCESTENDERECOBLOQ CODENDERECO  NUMBER(8,0)                                         CÓDIGO DO ENDEREÇO            OPERACIONAL                        —
PCESTENDERECOBLOQ     NUMLOTE VARCHAR2(20)                                             NÚMERO DO LOTE            OPERACIONAL                        —
PCESTENDERECOBLOQ       NUMOS NUMBER(10,0)                                 NÚMERO DA ORDEM DE SERVIÇO            OPERACIONAL                        —
PCESTENDERECOBLOQ   CODFILIAL  VARCHAR2(2)                                CÓDIGO DA FILIAL DE ESTOQUE            OPERACIONAL                        —
PCESTENDERECOBLOQ          QT NUMBER(20,8)                                                 QUANTIDADE            OPERACIONAL                        —
PCESTENDERECOBLOQ     CODOPER  VARCHAR2(2) MT PARA MOVIMENTAÇÃO EM TRÂSITO, E B PARA BLOQUEIO SIMPLES            OPERACIONAL                        —
PCESTENDERECOBLOQ       DTVAL         DATE                     Data de validade do endereço bloqueado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*