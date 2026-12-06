# 📊 Tabela: PCESTRUTURAAUX

### Estrutura de Colunas e Restrições

        Tabela          Coluna Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTRUTURAAUX CODESTRUTURAAUX NUMBER(10,0)                                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTRUTURAAUX       DESCRICAO VARCHAR2(40)                                          Sem descrição            OPERACIONAL                        —
PCESTRUTURAAUX          VOLUME NUMBER(20,8)                                          Sem descrição            OPERACIONAL                        —
PCESTRUTURAAUX        CODBARRA NUMBER(14,0)                                          Sem descrição            OPERACIONAL                        —
PCESTRUTURAAUX            PESO NUMBER(10,6)               Peso suportado pela estrutura.            OPERACIONAL                        —
PCESTRUTURAAUX           NUMOS NUMBER(10,0)                               Número da O.S.            OPERACIONAL                        —
PCESTRUTURAAUX        SITUACAO  NUMBER(2,0)                        Situação da estrutura            OPERACIONAL                        —
PCESTRUTURAAUX          NUMPED NUMBER(10,0) Indica o número do pedido da OS do carrinho.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*