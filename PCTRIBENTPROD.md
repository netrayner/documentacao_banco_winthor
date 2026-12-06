# 📊 Tabela: PCTRIBENTPROD

### Estrutura de Colunas e Restrições

       Tabela              Coluna  Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTRIBENTPROD             CODPROD   NUMBER(6,0)                                      Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCTRIBENTPROD           CODFILIAL   VARCHAR2(2)                 Código da filial de entrada do produto    CHAVE PRIMÁRIA (PK)                        —
PCTRIBENTPROD            UFORIGEM   VARCHAR2(2)                                UF de origem do produto    CHAVE PRIMÁRIA (PK)                        —
PCTRIBENTPROD          TIPOFORNEC   VARCHAR2(1)                                     Tipo do fornecedor    CHAVE PRIMÁRIA (PK)                        —
PCTRIBENTPROD           CODFIGURA   NUMBER(8,0)                            Código da figura tributária            OPERACIONAL                        —
PCTRIBENTPROD    CODTRIBPISCOFINS   NUMBER(4,0) Código da figura tributária para cálculo do PIS/COFINS            OPERACIONAL                        —
PCTRIBENTPROD CODEXCECAOPISCOFINS   NUMBER(6,0)                           Código da exceção PIS/COFINS CHAVE ESTRANGEIRA (FK)              PCEXPISCOFINS
PCTRIBENTPROD          CODFUNCCAD   NUMBER(8,0)                      Código do Empregado que Cadastrou            OPERACIONAL                        —
PCTRIBENTPROD          DTCADASTRO          DATE                                       Data do Cadastro            OPERACIONAL                        —
PCTRIBENTPROD                 OBS VARCHAR2(200)                                  Observação Tributação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*