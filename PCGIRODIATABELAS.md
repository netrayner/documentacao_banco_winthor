# 📊 Tabela: PCGIRODIATABELAS

### Estrutura de Colunas e Restrições

          Tabela        Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGIRODIATABELAS    TIPOTABELA  VARCHAR2(50) Tipo da tabela: Curva, sub-curva ou frequência            OPERACIONAL                        —
PCGIRODIATABELAS     DESCRICAO VARCHAR2(100)                            Descrição da tabela            OPERACIONAL                        —
PCGIRODIATABELAS         CHAVE  VARCHAR2(30)                             Código do registro    CHAVE PRIMÁRIA (PK)                        —
PCGIRODIATABELAS         ORDEM   NUMBER(6,0)                              Ordem de execução            OPERACIONAL                        —
PCGIRODIATABELAS    DTCADASTRO          DATE                               Data de cadastro            OPERACIONAL                        —
PCGIRODIATABELAS CODUSUARIOCAD   NUMBER(8,0)                Código do usuário que cadastrou            OPERACIONAL                        —
PCGIRODIATABELAS   DTALTERACAO          DATE                              Data de alteração            OPERACIONAL                        —
PCGIRODIATABELAS CODUSUARIOALT   NUMBER(8,0)                  Código do usuário que alterou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*