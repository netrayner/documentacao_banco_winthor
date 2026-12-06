# 📊 Tabela: PCEXPURGO

### Estrutura de Colunas e Restrições

   Tabela            Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEXPURGO       NUMTRANSWMS  NUMBER(10,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCEXPURGO           CODPROD   NUMBER(6,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCEXPURGO                QT  NUMBER(20,8)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO              TIPO   VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO           OBSTIPO VARCHAR2(400)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO  INTENSIDADEPRAGA   VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO              DATA          DATE                 Sem descrição            OPERACIONAL                        —
PCEXPURGO      DTFECHAMENTO          DATE                 Sem descrição            OPERACIONAL                        —
PCEXPURGO    EVIDENCIAPRAGA   VARCHAR2(1)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO OBSEVIDENCIAPRAGA VARCHAR2(400)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO    PRODUTOEXPURGO  VARCHAR2(60)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO     PARTICIPANTES VARCHAR2(400)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO CONDICOESAMBIENTE VARCHAR2(400)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO          EXECUTOR  VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO       COORDENADOR  VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO        SUPERVISOR  VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO    ACOMPANHAMENTO  VARCHAR2(40)                 Sem descrição            OPERACIONAL                        —
PCEXPURGO     DTVERIFICACAO          DATE                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*