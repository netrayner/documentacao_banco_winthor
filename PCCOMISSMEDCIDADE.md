# 📊 Tabela: PCCOMISSMEDCIDADE

### Estrutura de Colunas e Restrições

           Tabela          Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMISSMEDCIDADE       CODFILIAL  VARCHAR2(2)                                  Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSMEDCIDADE         TIPOCAD  VARCHAR2(1) Tipo de Cadastro da Cidade [I-Inclusão;E-Exceção]    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSMEDCIDADE       CODCIDADE  NUMBER(6,0)                          Código da Cidade no IBGE    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSMEDCIDADE         CODUSUR  NUMBER(6,0)                                 Código do Usuário            OPERACIONAL                        —
PCCOMISSMEDCIDADE CODFUNCCADASTRO  NUMBER(8,0)                              Funcionário cadastro            OPERACIONAL                        —
PCCOMISSMEDCIDADE      DTCADASTRO         DATE                                     Data Cadastro            OPERACIONAL                        —
PCCOMISSMEDCIDADE   CODFUNCULTALT  NUMBER(8,0)                      Funcionário última alteração            OPERACIONAL                        —
PCCOMISSMEDCIDADE        DTULTALT         DATE                               Data últ. Alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*