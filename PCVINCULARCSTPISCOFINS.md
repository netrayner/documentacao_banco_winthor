# 📊 Tabela: PCVINCULARCSTPISCOFINS

### Estrutura de Colunas e Restrições

                Tabela        Coluna Tipo/Tamanho  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVINCULARCSTPISCOFINS     CODFILIAL  VARCHAR2(2)     Codigo da Filial    CHAVE PRIMÁRIA (PK)                        —
PCVINCULARCSTPISCOFINS      CSTVENDA  NUMBER(3,0)         CST de venda    CHAVE PRIMÁRIA (PK)                        —
PCVINCULARCSTPISCOFINS CSTTRANSPORTE  NUMBER(3,0)    CST de transporte    CHAVE PRIMÁRIA (PK)                        —
PCVINCULARCSTPISCOFINS       PERCPIS NUMBER(10,2)    Percentual de Pis            OPERACIONAL                        —
PCVINCULARCSTPISCOFINS    PERCCOFINS NUMBER(10,2) Percentual de cofins            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*