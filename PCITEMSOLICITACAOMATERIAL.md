# 📊 Tabela: PCITEMSOLICITACAOMATERIAL

### Estrutura de Colunas e Restrições

                   Tabela                 Coluna   Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCITEMSOLICITACAOMATERIAL      NUMEROSOLICITACAO   NUMBER(10,0)         Número da Solicitação a que pertence            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL             CODPRODUTO    NUMBER(6,0)                            Código do Produto            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL             QUANTIDADE    NUMBER(6,0)                                   Quantidade            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL           QTDEATENDIDA   NUMBER(14,8)                Quantidade de itens atendidos            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL          QTDEREJEITADA   NUMBER(14,8)               Quantidade de itens rejeitados            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL            QTDECOTACAO   NUMBER(14,8)             Quantidade de itens para cotação            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL     MOTIVOREJEICAOITEM VARCHAR2(2000)                   Motivo da rejeição do item            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL             STATUSITEM    VARCHAR2(2)                               Status do item            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL    DATAATENDIMENTOITEM           DATE                  Data do Atendimento do Item            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL CODFUNCATENDIMENTOITEM    NUMBER(6,0) Código do Funcionário do Atendimento do item            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL             DATAACEITE           DATE         Data aceite dos itens da solicitação            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL     CODFUNCACEITEITENS    NUMBER(6,0)   Código do funcionário do aceite dos itens.            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL              CODFILIAL    VARCHAR2(2)     Código da filial de atendimento do item.            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL               CODCONTA   NUMBER(10,0)                              Codigo da conta            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL               DTCANCEL           DATE                         Data do cancelamento            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL          CODFUNCCANCEL    NUMBER(8,0)    Código do funcionário que cancelou o item            OPERACIONAL                        —
PCITEMSOLICITACAOMATERIAL                 RECNUM    NUMBER(8,0)       Número do lançamento do contas a pagar            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*