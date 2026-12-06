# 📊 Tabela: PCSOLICITACAOMATERIAL

### Estrutura de Colunas e Restrições

               Tabela                  Coluna   Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSOLICITACAOMATERIAL       NUMEROSOLICITACAO   NUMBER(10,0)                            Número da Solicitação            OPERACIONAL                        —
PCSOLICITACAOMATERIAL             DATACRIACAO           DATE                   Data da Criação da Solicitação            OPERACIONAL                        —
PCSOLICITACAOMATERIAL           DATAAPROVACAO           DATE                 Data da Aprovação da Solicitação            OPERACIONAL                        —
PCSOLICITACAOMATERIAL            DATAREJEICAO           DATE                  Data da Rejeição da Solicitação            OPERACIONAL                        —
PCSOLICITACAOMATERIAL                  STATUS    VARCHAR2(1)                            Status da Solicitação            OPERACIONAL                        —
PCSOLICITACAOMATERIAL      CODFUNCSOLICITANTE    NUMBER(8,0)                          Funcionário Solicitante            OPERACIONAL                        —
PCSOLICITACAOMATERIAL      CODFUNCBENEFICIADO    NUMBER(8,0)                          Funcionário Beneficiado            OPERACIONAL                        —
PCSOLICITACAOMATERIAL    CODFUNCAPROVAREJEITA    NUMBER(8,0)                Funcionário Aprovação ou Rejeição            OPERACIONAL                        —
PCSOLICITACAOMATERIAL                  MOTIVO VARCHAR2(2000)                            Motivo da Solicitação            OPERACIONAL                        —
PCSOLICITACAOMATERIAL                DTCANCEL           DATE                             Data do cancelamento            OPERACIONAL                        —
PCSOLICITACAOMATERIAL           CODFUNCCANCEL    NUMBER(8,0) Código do funcionário que cancelou a solicitação            OPERACIONAL                        —
PCSOLICITACAOMATERIAL           DATADEVOLUCAO           DATE                                Data da devolução            OPERACIONAL                        —
PCSOLICITACAOMATERIAL NUMEROSOLICITACAOORIGEM   NUMBER(10,0)                  Número da solicitação de origem            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*