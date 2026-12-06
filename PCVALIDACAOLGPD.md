# 📊 Tabela: PCVALIDACAOLGPD

### Estrutura de Colunas e Restrições

         Tabela       Coluna  Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVALIDACAOLGPD CODVALIDACAO   NUMBER(8,0)                                  Identificador único    CHAVE PRIMÁRIA (PK)                        —
PCVALIDACAOLGPD    CODTABELA   NUMBER(8,0)          Código que referência a tabela PCTABELALGPD CHAVE ESTRANGEIRA (FK)               PCTABELALGPD
PCVALIDACAOLGPD    DESCRICAO VARCHAR2(200)                               Descrição da validação            OPERACIONAL                        —
PCVALIDACAOLGPD          SQL          CLOB                       SQL responsável pela validação            OPERACIONAL                        —
PCVALIDACAOLGPD         HASH  VARCHAR2(32)             Hash para garantir a fidelidade do dados            OPERACIONAL                        —
PCVALIDACAOLGPD    MATRICULA   NUMBER(8,0) Código da matrícula do usuário que gravou o registro            OPERACIONAL                        —
PCVALIDACAOLGPD     DATAHORA          DATE                  Data e hora da gravação do registro            OPERACIONAL                        —
PCVALIDACAOLGPD     MENSAGEM          CLOB    Mensagem apresentada na validação da anonimização            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*