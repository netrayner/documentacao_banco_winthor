# 📊 Tabela: PCIMPORTCOMPACTA

### Estrutura de Colunas e Restrições

          Tabela          Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCIMPORTCOMPACTA       SEQUENCIA  NUMBER(20,0)                         Sequência da tabela    CHAVE PRIMÁRIA (PK)                        —
PCIMPORTCOMPACTA     TIPOIMPOSTO  VARCHAR2(20)   Tipo de Imposto (ICMS, PIS, COFINS ou IPI            OPERACIONAL                        —
PCIMPORTCOMPACTA IDENTIFICARTRIB VARCHAR2(200)                 Identificação de tributação            OPERACIONAL                        —
PCIMPORTCOMPACTA      DESTINACAO  VARCHAR2(50)     Destinação que vem no arquivo importado            OPERACIONAL                        —
PCIMPORTCOMPACTA       ICMS_ALIQ  NUMBER(18,4)                            Alíquota de ICMS            OPERACIONAL                        —
PCIMPORTCOMPACTA    ICMS_ST_ALIQ  NUMBER(18,4)                         Alíquota de ICMS ST            OPERACIONAL                        —
PCIMPORTCOMPACTA     ICMS_ST_MVA  NUMBER(18,4)                     Alíquota de ICMS ST MVA            OPERACIONAL                        —
PCIMPORTCOMPACTA  ICMS_ST_MVA_AJ  NUMBER(18,4)            Alíquota de ICMS ST MVA Ajustado            OPERACIONAL                        —
PCIMPORTCOMPACTA        PIS_ALIQ  NUMBER(18,4)                             Alíquota do PIS            OPERACIONAL                        —
PCIMPORTCOMPACTA     COFINS_ALIQ  NUMBER(18,4)                          Alíquota da COFINS            OPERACIONAL                        —
PCIMPORTCOMPACTA         PIS_CST  NUMBER(18,4)           Código Situação Tributária do PIS            OPERACIONAL                        —
PCIMPORTCOMPACTA      COFINS_CST  NUMBER(18,4)        Código Situação Tributária da COFINS            OPERACIONAL                        —
PCIMPORTCOMPACTA    PIS_P_RED_BC  NUMBER(18,4)    Alíquota da Base Cálc. Da Redução do PIS            OPERACIONAL                        —
PCIMPORTCOMPACTA COFINS_P_RED_BC  NUMBER(18,4) Alíquota da Base Cálc. Da Redução da COFINS            OPERACIONAL                        —
PCIMPORTCOMPACTA        IPI_ALIQ  NUMBER(18,4)                             Alíquota do IPI            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*