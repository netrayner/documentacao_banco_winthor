# 📊 Tabela: PCCONFIGCLASSECLIMED

### Estrutura de Colunas e Restrições

              Tabela             Coluna  Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONFIGCLASSECLIMED          CODCONFIG   NUMBER(2,0)                          Código    CHAVE PRIMÁRIA (PK)                        —
PCCONFIGCLASSECLIMED  DESCRICAORESUMIDA  VARCHAR2(40)              Descrição resumida            OPERACIONAL                        —
PCCONFIGCLASSECLIMED DESCRICAODETALHADA VARCHAR2(250)             Descrição detalhada            OPERACIONAL                        —
PCCONFIGCLASSECLIMED        SELECIONADA   VARCHAR2(1)                     Selecionada            OPERACIONAL                        —
PCCONFIGCLASSECLIMED   ABATERDEVOLUCOES   VARCHAR2(1) Define se irá abater devoluções            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*