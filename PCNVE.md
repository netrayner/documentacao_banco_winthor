# 📊 Tabela: PCNVE

### Estrutura de Colunas e Restrições

Tabela            Coluna  Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
 PCNVE           CODPROD   NUMBER(6,0)          Código do produto    CHAVE PRIMÁRIA (PK)                        —
 PCNVE            CODNVE   VARCHAR2(8)           Código NVE (NCM)            OPERACIONAL                        —
 PCNVE          CODNIVEL  VARCHAR2(10)                      Nível            OPERACIONAL                        —
 PCNVE       CODATRIBUTO  VARCHAR2(10)         Código do atributo            OPERACIONAL                        —
 PCNVE      DESCATRIBUTO VARCHAR2(100)      Descrição do atributo            OPERACIONAL                        —
 PCNVE  CODESPECIFICACAO  VARCHAR2(10)    Código da especificação            OPERACIONAL                        —
 PCNVE DESCESPECIFICACAO VARCHAR2(100) Descrição da especificação            OPERACIONAL                        —
 PCNVE        UNIDADENVE  VARCHAR2(10)   Unidade de medida do NVE            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*