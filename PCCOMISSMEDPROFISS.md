# 📊 Tabela: PCCOMISSMEDPROFISS

### Estrutura de Colunas e Restrições

            Tabela          Coluna Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMISSMEDPROFISS       CODFILIAL  VARCHAR2(2)                                     Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSMEDPROFISS      TIPOCOMISS  VARCHAR2(1)              Tpo de Comissão [F-Fornecedor; M-Marca]    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSMEDPROFISS       CODCOMISS  NUMBER(9,0) Código da Comissão para o Tipo de Comissão informado    CHAVE PRIMÁRIA (PK)                        —
PCCOMISSMEDPROFISS       PERCOMISS  NUMBER(8,4)                               Percentual de Comissão            OPERACIONAL                        —
PCCOMISSMEDPROFISS CODFUNCCADASTRO  NUMBER(8,0)                                 Funcionário cadastro            OPERACIONAL                        —
PCCOMISSMEDPROFISS      DTCADASTRO         DATE                                        Data Cadastro            OPERACIONAL                        —
PCCOMISSMEDPROFISS   CODFUNCULTALT  NUMBER(8,0)                         Funcionário última alteração            OPERACIONAL                        —
PCCOMISSMEDPROFISS        DTULTALT         DATE                                  Data últ. Alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*