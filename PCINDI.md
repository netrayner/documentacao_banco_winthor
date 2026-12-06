# 📊 Tabela: PCINDI

### Estrutura de Colunas e Restrições

Tabela        Coluna Tipo/Tamanho                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINDI    NUMINDENIZ NUMBER(10,0)                                                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINDI       CODPROD  NUMBER(6,0)                                                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINDI            QT NUMBER(20,6)                                                                           Sem descrição            OPERACIONAL                        —
PCINDI        PVENDA NUMBER(12,3)                                                                           Sem descrição            OPERACIONAL                        —
PCINDI       PERDESC  NUMBER(5,2)                                                                           Sem descrição            OPERACIONAL                        —
PCINDI       PTABELA NUMBER(12,3)                                                                           Sem descrição            OPERACIONAL                        —
PCINDI       QTDEVOL NUMBER(14,6)                                         Quantidade devolvida da indenização.             OPERACIONAL                        —
PCINDI     NUMULTPED NUMBER(10,0)                                 Número do Último Pedido de Venda do Produto.             OPERACIONAL                        —
PCINDI           OBS VARCHAR2(60)                                  Indica a observação da troca (Indenização).             OPERACIONAL                        —
PCINDI  NUMNOTAVENDA NUMBER(10,0)                                                Número da nota fiscal de venda            OPERACIONAL                        —
PCINDI NUMTRANSVENDA NUMBER(10,0)                                                   Número transação pedido tv1            OPERACIONAL                        —
PCINDI      RECOLHER  VARCHAR2(1) Quando marcado indica que a mercadoria será devolvida a empresa pelo cliente.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*