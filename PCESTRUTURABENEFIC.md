# 📊 Tabela: PCESTRUTURABENEFIC

### Estrutura de Colunas e Restrições

            Tabela          Coluna Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTRUTURABENEFIC    CODPRODBENEF  NUMBER(6,0)                   Código do Produto beneficiado    CHAVE PRIMÁRIA (PK)                        —
PCESTRUTURABENEFIC   CODPRODINSUMO  NUMBER(6,0)                                Código do Insumo    CHAVE PRIMÁRIA (PK)                        —
PCESTRUTURABENEFIC              QT NUMBER(14,8)                                      Quantidade            OPERACIONAL                        —
PCESTRUTURABENEFIC      DTCADASTRO         DATE                                Data do Cadastro            OPERACIONAL                        —
PCESTRUTURABENEFIC CODFUNCCADASTRO  NUMBER(8,0)                         Código usuário cadastro            OPERACIONAL                        —
PCESTRUTURABENEFIC      DTULTALTER         DATE                           Data última alteração            OPERACIONAL                        —
PCESTRUTURABENEFIC CODFUNCULTALTER  NUMBER(8,0)                 Código usuário última alteração            OPERACIONAL                        —
PCESTRUTURABENEFIC    CODESTRUTURA  NUMBER(6,0)      Campo para armazenar código da  estrutura.    CHAVE PRIMÁRIA (PK)                        —
PCESTRUTURABENEFIC       DESCRICAO VARCHAR2(40) Campo para armazenar a descrição da  estrutura.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*