# 📊 Tabela: PCALCADACONTAGERENCIALI

### Estrutura de Colunas e Restrições

                 Tabela             Coluna Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCALCADACONTAGERENCIALI          CODFILIAL  VARCHAR2(2)                 Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCALCADACONTAGERENCIALI           CODCONTA NUMBER(10,0)        Código da conta gerencial    CHAVE PRIMÁRIA (PK)                        —
PCALCADACONTAGERENCIALI           CODAUTOR  NUMBER(8,0)  Código do autorizante principal    CHAVE PRIMÁRIA (PK)                        —
PCALCADACONTAGERENCIALI CODAUTORSECUNDARIO  NUMBER(8,0) Código do autorizante secundário    CHAVE PRIMÁRIA (PK)                        —
PCALCADACONTAGERENCIALI      CODUSUARIOINC  NUMBER(8,0)    Código do usuário que incluiu            OPERACIONAL                        —
PCALCADACONTAGERENCIALI         DTINCLUSAO         DATE   Data de inclusão do lançamento            OPERACIONAL                        —
PCALCADACONTAGERENCIALI            VLIMITE NUMBER(22,6)                  Valor do limite    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*