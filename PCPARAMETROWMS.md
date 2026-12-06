# 📊 Tabela: PCPARAMETROWMS

### Estrutura de Colunas e Restrições

        Tabela         Coluna   Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPARAMETROWMS           NOME   VARCHAR2(50)                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPARAMETROWMS          VALOR  VARCHAR2(100)                                 Sem descrição            OPERACIONAL                        —
PCPARAMETROWMS      DESCRICAO VARCHAR2(1000)                                 Sem descrição            OPERACIONAL                        —
PCPARAMETROWMS      CODFILIAL    VARCHAR2(2)          Indica o codigo da filial.    CHAVE PRIMÁRIA (PK)                        —
PCPARAMETROWMS           TIPO   VARCHAR2(20)           Tipo de dado do parâmetro            OPERACIONAL                        —
PCPARAMETROWMS         TITULO   VARCHAR2(80)                 Título do parâmetro            OPERACIONAL                        —
PCPARAMETROWMS       PROCESSO   VARCHAR2(20)     Processo logístico do parâmetro            OPERACIONAL                        —
PCPARAMETROWMS CODAGRUPAMENTO    NUMBER(2,0)          Agrupamento dos parâmetros CHAVE ESTRANGEIRA (FK)        PCPARAMETROWMSAGRUP
PCPARAMETROWMS         NUMSEQ    NUMBER(4,0) Sequência de ordenação do parâmetro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*