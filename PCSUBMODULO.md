# 📊 Tabela: PCSUBMODULO

### Estrutura de Colunas e Restrições

     Tabela       Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUBMODULO    CODMODULO  NUMBER(4,0)                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSUBMODULO CODSUBMODULO  NUMBER(4,0)                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSUBMODULO    SUBMODULO VARCHAR2(40)                                          Sem descrição            OPERACIONAL                        —
PCSUBMODULO   EXIBIRMENU  VARCHAR2(1)                                          Sem descrição            OPERACIONAL                        —
PCSUBMODULO      AUTMENU NUMBER(10,0)                                          Sem descrição            OPERACIONAL                        —
PCSUBMODULO         FIID VARCHAR2(50) Identificação do submodulo no FLUIG Identity            OPERACIONAL                        —
PCSUBMODULO   DTMXSALTER         DATE                                          Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*