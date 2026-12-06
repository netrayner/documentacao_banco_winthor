# 📊 Tabela: PCCERTIFIC

### Estrutura de Colunas e Restrições

    Tabela           Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCERTIFIC      CODCERTIFIC  NUMBER(8,0)                                     Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCERTIFIC          CODPROD  NUMBER(6,0)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC            SERIE  VARCHAR2(1)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC          TIPODOC  VARCHAR2(1)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC            MARCA VARCHAR2(40)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC             TIPO  VARCHAR2(1)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC           CLASSE VARCHAR2(40)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC           ESTADO  VARCHAR2(2)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC      PERCUMIDADE  NUMBER(6,3)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC       PERCMATEST  NUMBER(6,3)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC     PERCQUEBRADO  NUMBER(6,3)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC          PRODUTO VARCHAR2(40)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC            GRUPO VARCHAR2(40)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC         SUBGRUPO VARCHAR2(40)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC         DTINICIO         DATE                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC           DTVENC         DATE                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC          PESOLIQ NUMBER(16,4)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC    PESOUTILIZADO NUMBER(16,4)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC      ESTEMITSELO VARCHAR2(80)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC ESTEMITCLASSIFIC VARCHAR2(80)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC       MENSAGEMNF VARCHAR2(80)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC   NUMCERTIFICADO VARCHAR2(20)                                     Sem descrição            OPERACIONAL                        —
PCCERTIFIC        CODFILIAL  VARCHAR2(2)                        Código da filial            OPERACIONAL                        —
PCCERTIFIC          NUMLOTE VARCHAR2(15) Indica o número do lote do certificado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*