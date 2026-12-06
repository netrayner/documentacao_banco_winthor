# 📊 Tabela: PCEXPISCOFINSITEM

### Estrutura de Colunas e Restrições

           Tabela                   Coluna Tipo/Tamanho                                                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEXPISCOFINSITEM               CODEXCECAO  NUMBER(6,0)                                                                     Código da exceção PIS/COFINS    CHAVE PRIMÁRIA (PK)                        —
PCEXPISCOFINSITEM         TIPOMOVIMENTACAO  VARCHAR2(2)                                                                                              Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCEXPISCOFINSITEM                CODFISCAL  NUMBER(8,0)                                                                                              Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCEXPISCOFINSITEM                  SUFRAMA  VARCHAR2(1)                                                                                              Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCEXPISCOFINSITEM               TIPOPESSOA  VARCHAR2(1)                                                                                              Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCEXPISCOFINSITEM                   PERPIS NUMBER(12,4)                                                                                              Sem descrição            OPERACIONAL                        —
PCEXPISCOFINSITEM                PERCOFINS NUMBER(12,4)                                                                                              Sem descrição            OPERACIONAL                        —
PCEXPISCOFINSITEM          PISCOFINSRETIDO  VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCEXPISCOFINSITEM      CODSITTRIBPISCOFINS  NUMBER(3,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCEXPISCOFINSITEM   CODSITTRIBPISCOFINSDEV  NUMBER(3,0)                                                                                              Sem descrição            OPERACIONAL                        —
PCEXPISCOFINSITEM         VLPAUTAPISCOFINS NUMBER(18,6)                                                                                              Sem descrição            OPERACIONAL                        —
PCEXPISCOFINSITEM          USAPISCOFINSLIT  VARCHAR2(1)                                                                                              Sem descrição            OPERACIONAL                        —
PCEXPISCOFINSITEM         BASEPISCOFINSLIT NUMBER(18,6)                                                                                              Sem descrição            OPERACIONAL                        —
PCEXPISCOFINSITEM                 VLPISLIT NUMBER(18,6)                                                                                              Sem descrição            OPERACIONAL                        —
PCEXPISCOFINSITEM              VLCOFINSLIT NUMBER(18,6)                                                                                              Sem descrição            OPERACIONAL                        —
PCEXPISCOFINSITEM GERABASEPISCOFINSSEMALIQ  VARCHAR2(1) Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*