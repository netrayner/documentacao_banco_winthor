# 📊 Tabela: PCSPEDECFLANCAMENTO

### Estrutura de Colunas e Restrições

             Tabela                 Coluna  Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSPEDECFLANCAMENTO                     ID        NUMBER                      Identificador único do registro (PK)    CHAVE PRIMÁRIA (PK)                        —
PCSPEDECFLANCAMENTO          IDPLANOCONTAS   NUMBER(8,0)     Identificador da conta no plano de contas do SPED ECF            OPERACIONAL                        —
PCSPEDECFLANCAMENTO              CODFILIAL   VARCHAR2(2)                              Cód. da filial do lançamento            OPERACIONAL                        —
PCSPEDECFLANCAMENTO              HISTORICO VARCHAR2(200)                        Motivo ou finalidade do lançamento            OPERACIONAL                        —
PCSPEDECFLANCAMENTO            TIPOPERIODO       CHAR(1)               T = período trimestral ou A = período anual            OPERACIONAL                        —
PCSPEDECFLANCAMENTO            PERIODOLANC   NUMBER(2,0) 1 a 4 para período trimestral e 1 a 12 para período anual            OPERACIONAL                        —
PCSPEDECFLANCAMENTO                    ANO   NUMBER(4,0)                                         Ano do lançamento            OPERACIONAL                        —
PCSPEDECFLANCAMENTO              DTCRIACAO          DATE             Data da criação do registro no banco de dados            OPERACIONAL                        —
PCSPEDECFLANCAMENTO PREENCHIMENTOINCORRETO       CHAR(1)                                                       Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*