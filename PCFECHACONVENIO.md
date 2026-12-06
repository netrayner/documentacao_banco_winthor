# 📊 Tabela: PCFECHACONVENIO

### Estrutura de Colunas e Restrições

         Tabela            Coluna Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFECHACONVENIO     NUMFECHAMENTO  NUMBER(8,0)                    NÚMERO DO FECHAMENTO.    CHAVE PRIMÁRIA (PK)                        —
PCFECHACONVENIO         CODFILIAL  VARCHAR2(2)                           CÓDIGO FILIAL.            OPERACIONAL                        —
PCFECHACONVENIO            CODCLI  NUMBER(6,0)                          CÓDIGO CLIENTE.            OPERACIONAL                        —
PCFECHACONVENIO        DTFECPREST         DATE                          DATA PRESTAÇÃO.            OPERACIONAL                        —
PCFECHACONVENIO          DTFECREL         DATE               DATA FECHAMENTO RELATÓRIO.            OPERACIONAL                        —
PCFECHACONVENIO           DTFECNF         DATE                DATA FECHAMENTO CONVÊNIO.            OPERACIONAL                        —
PCFECHACONVENIO   CODFUNCFECPREST  NUMBER(8,0)          CÓD. FUNCIONÁRIO DO FECHAMENTO.            OPERACIONAL                        —
PCFECHACONVENIO     CODFUNCFECREL  NUMBER(8,0) CÓD. FUNCIONÁRIO QUE GEROU O  RELATÓRIO.            OPERACIONAL                        —
PCFECHACONVENIO      CODFUNCFECNF  NUMBER(8,0)          CÓD. FUNCIONÁRIO DO FECHAMENTO.            OPERACIONAL                        —
PCFECHACONVENIO NUMTRANSVENDADEST NUMBER(10,0)                        NÚMERO DO TÍTULO.            OPERACIONAL                        —
PCFECHACONVENIO         PRESTDEST  VARCHAR2(2)                        NÚMERO PRESTAÇÃO.            OPERACIONAL                        —
PCFECHACONVENIO        NUMVIASREL NUMBER(10,0)                 NÚMERO DE VIA RELATÓRIO.            OPERACIONAL                        —
PCFECHACONVENIO          SITUACAO  VARCHAR2(2)                                SITUAÇÃO.            OPERACIONAL                        —
PCFECHACONVENIO   NUMTRANSVENDANF NUMBER(10,0)                         NÚMERO DA VENDA.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*