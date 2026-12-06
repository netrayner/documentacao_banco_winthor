# 📊 Tabela: PCCENTROCUSTO

### Estrutura de Colunas e Restrições

       Tabela                    Coluna Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCENTROCUSTO                 DESCRICAO VARCHAR2(40)                            Descrição do Centro de Custo.            OPERACIONAL                        —
PCCENTROCUSTO            CODCENTROCUSTO VARCHAR2(40)                                                      Sem descrição            OPERACIONAL                        —
PCCENTROCUSTO             RECEBE_LANCTO  VARCHAR2(1) Indica se o Nível do Centro de custos recebe lançamentos            OPERACIONAL                        —
PCCENTROCUSTO                     ATIVO  VARCHAR2(1)        Indica se o Nível do Centro de custos está ativo.            OPERACIONAL                        —
PCCENTROCUSTO         CODIGOCENTROCUSTO VARCHAR2(40)                                Código do centro de custo    CHAVE PRIMÁRIA (PK)                        —
PCCENTROCUSTO CODIGOCENTROCUSTOINTFOLHA VARCHAR2(40)                                Cód. Centro de Custo - RM            OPERACIONAL                        —
PCCENTROCUSTO                DTINCLUSAO         DATE                                         Data de Inclusão            OPERACIONAL                        —
PCCENTROCUSTO               DTALTERACAO         DATE                                        Data de Alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*