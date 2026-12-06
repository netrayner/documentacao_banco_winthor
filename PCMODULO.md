# 📊 Tabela: PCMODULO

### Estrutura de Colunas e Restrições

  Tabela      Coluna Tipo/Tamanho                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMODULO   CODMODULO  NUMBER(4,0)                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMODULO      MODULO VARCHAR2(40)                                       Sem descrição            OPERACIONAL                        —
PCMODULO   NUMVERSAO  NUMBER(4,2)                                       Sem descrição            OPERACIONAL                        —
PCMODULO DTULTVERSAO         DATE                                       Sem descrição            OPERACIONAL                        —
PCMODULO  EXIBIRMENU  VARCHAR2(1)                                       Sem descrição            OPERACIONAL                        —
PCMODULO     AUTMENU NUMBER(10,0)                                       Sem descrição            OPERACIONAL                        —
PCMODULO        FIID VARCHAR2(50) Identificação do modulo no FLUIG Identity            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*