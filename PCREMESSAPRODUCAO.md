# 📊 Tabela: PCREMESSAPRODUCAO

### Estrutura de Colunas e Restrições

           Tabela     Coluna   Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCREMESSAPRODUCAO       DATA           DATE                   Data atual da inserção            OPERACIONAL                        —
PCREMESSAPRODUCAO  CODFILIAL   VARCHAR2(20)             Filial da emissão da remessa            OPERACIONAL                        —
PCREMESSAPRODUCAO QUANTIDADE   NUMBER(20,6) Quantidade de itens inseridos na remessa            OPERACIONAL                        —
PCREMESSAPRODUCAO     STATUS    VARCHAR2(1)                        STATUS DA REMESSA            OPERACIONAL                        —
PCREMESSAPRODUCAO   DTCANCEL           DATE                     Data de cancelamento            OPERACIONAL                        —
PCREMESSAPRODUCAO  DESCRICAO  VARCHAR2(250)                          Descrição Curta            OPERACIONAL                        —
PCREMESSAPRODUCAO NUMREMESSA   NUMBER(20,0)                 Identificador da remessa    CHAVE PRIMÁRIA (PK)                        —
PCREMESSAPRODUCAO        OBS VARCHAR2(1000)                               Observação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*