# 📊 Tabela: PCCOMISSMEDTELEV

### Estrutura de Colunas e Restrições

          Tabela          Coluna Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMISSMEDTELEV       CODFILIAL  VARCHAR2(2)                                     Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSMEDTELEV      TIPOCOMISS  VARCHAR2(1)              Tpo de Comissão [F-Fornecedor; M-Marca]    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSMEDTELEV       CODCOMISS  NUMBER(9,0) Código da Comissão para o Tipo de Comissão informado    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSMEDTELEV       PERCOMISS  NUMBER(8,4)                               Percentual de Comissão            OPERACIONAL                        —
PCCOMISSMEDTELEV CODFUNCCADASTRO  NUMBER(8,0)                                 Funcionário cadastro            OPERACIONAL                        —
PCCOMISSMEDTELEV      DTCADASTRO         DATE                                        Data Cadastro            OPERACIONAL                        —
PCCOMISSMEDTELEV   CODFUNCULTALT  NUMBER(8,0)                         Funcionário última alteração            OPERACIONAL                        —
PCCOMISSMEDTELEV        DTULTALT         DATE                                  Data últ. Alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*