# 📊 Tabela: PCINVENTROT

### Estrutura de Colunas e Restrições

     Tabela                         Coluna  Tipo/Tamanho                                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINVENTROT                      NUMINVENT   NUMBER(8,0)                                                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINVENTROT                           DATA          DATE                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                      CODFILIAL   VARCHAR2(2)                                                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINVENTROT                        CODPROD   NUMBER(6,0)                                                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINVENTROT                            QT1  NUMBER(22,8)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                            QT2  NUMBER(22,8)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                            QT3  NUMBER(22,8)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                       QTESTGER  NUMBER(22,8)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                      DATACONT1          DATE                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                      DATACONT2          DATE                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                      DATACONT3          DATE                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT1CX  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT2CX  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT3CX  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT1CT  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT2CT  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT3CT  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT1UN  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT2UN  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT3UN  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT1LJ  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT2LJ  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                          QT3LJ  NUMBER(16,3)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT                         NUMSEQ  NUMBER(10,0)                                                                                  Sem descrição            OPERACIONAL                        —
PCINVENTROT             CODFUNCATUALIZACAO   NUMBER(8,0)                                                Código do funcionario da atualização.            OPERACIONAL                        —
PCINVENTROT                  DTATUALIZACAO          DATE                                                                 Data da atualização.            OPERACIONAL                        —
PCINVENTROT                CODFUNCMONTAGEM   NUMBER(8,0)                                    Indica o código do funcionário montador do bônus.            OPERACIONAL                        —
PCINVENTROT                       CODLOCAL  VARCHAR2(20)                                                                     Código do local.    CHAVE PRIMÁRIA (PK)                        —
PCINVENTROT                      QTAVARIA1  NUMBER(18,4)                                                 Quantidade avaria primeira contagem.            OPERACIONAL                        —
PCINVENTROT                      QTAVARIA2  NUMBER(18,4)                                                  Quantidade avaria segunda contagem.            OPERACIONAL                        —
PCINVENTROT                      QTAVARIA3  NUMBER(18,4)                                                 Quantidade avaria terceira contagem.            OPERACIONAL                        —
PCINVENTROT                   INVENTAVARIA   VARCHAR2(1)                                                                 Inventariar avarias.            OPERACIONAL                        —
PCINVENTROT               AVARIAATUALIZADA   VARCHAR2(1)                                                                 Avarias atualizadas.            OPERACIONAL                        —
PCINVENTROT                         QTCONT  NUMBER(22,8)                                                         Estoque Contábil do produto.            OPERACIONAL                        —
PCINVENTROT                          CUSTO  NUMBER(18,6)                                                                    Custo do produto.            OPERACIONAL                        —
PCINVENTROT                   DATAFECCONT1          DATE                                                                 Data de conferência.            OPERACIONAL                        —
PCINVENTROT                   DATAFECCONT2          DATE                                                                 Data de conferência.            OPERACIONAL                        —
PCINVENTROT                   DATAFECCONT3          DATE                                                                 Data de conferência.            OPERACIONAL                        —
PCINVENTROT                    CODFUNCFEC1   NUMBER(8,0)                                                               Código do funcionário.            OPERACIONAL                        —
PCINVENTROT                    CODFUNCFEC2   NUMBER(8,0)                                                               Código do funcionário.            OPERACIONAL                        —
PCINVENTROT                    CODFUNCFEC3   NUMBER(8,0)                                                               Código do funcionário.            OPERACIONAL                        —
PCINVENTROT                          QTEST  NUMBER(22,8)                                                          Estoque Contábil do produto            OPERACIONAL                        —
PCINVENTROT           QTUTILIZAATUALIZACAO  NUMBER(22,8)                                      Quantidade utilizada na atualização do estoque.            OPERACIONAL                        —
PCINVENTROT                       DTCANCEL          DATE                                                                 Data de cancelamento            OPERACIONAL                        —
PCINVENTROT                  CODFUNCCANCEL   NUMBER(8,0)                                                                 Usuário cancelamento            OPERACIONAL                        —
PCINVENTROT        INVENTARIASOMENTEAVARIA   VARCHAR2(1)                                                            Inventaria somente avaria            OPERACIONAL                        —
PCINVENTROT                   CODFUNCCONT1   NUMBER(8,0)                                           Código do primeiro funcionário da contagem            OPERACIONAL                        —
PCINVENTROT                   CODFUNCCONT2   NUMBER(8,0)                                            Código do segundo funcionário da contagem            OPERACIONAL                        —
PCINVENTROT                   CODFUNCCONT3   NUMBER(8,0)                                           Código do terceiro funcionário da contagem            OPERACIONAL                        —
PCINVENTROT          DTATUALIZACAONUMSERIE          DATE                                           Data de atualização inventario num. Serie.            OPERACIONAL                        —
PCINVENTROT                           NOME  VARCHAR2(50)                                                                   Nome do inventário            OPERACIONAL                        —
PCINVENTROT                ALTEROUCONTAGEM   VARCHAR2(1)                       Flag para validar se houve alteração na contagem do inventário            OPERACIONAL                        —
PCINVENTROT                      QTINDENIZ  NUMBER(20,6)                                         QTINDENIZ antes da atualização do inventario            OPERACIONAL                        —
PCINVENTROT                 GERARNFENTRADA   VARCHAR2(1)                          Indica se foi gerada NF de entrada do inventário pela 1188.            OPERACIONAL                        —
PCINVENTROT                      QTESTGER1  NUMBER(22,8)                              Quantidade de estoque gerencial no momento da contagem.            OPERACIONAL                        —
PCINVENTROT                      QTESTGER2  NUMBER(22,8)                              Quantidade de estoque gerencial no momento da contagem.            OPERACIONAL                        —
PCINVENTROT                      QTESTGER3  NUMBER(22,8)                              Quantidade de estoque gerencial no momento da contagem.            OPERACIONAL                        —
PCINVENTROT                      QTRESERV1  NUMBER(22,8)                              Quantidade de estoque reservado no momento da contagem.            OPERACIONAL                        —
PCINVENTROT                      QTRESERV2  NUMBER(22,8)                              Quantidade de estoque reservado no momento da contagem.            OPERACIONAL                        —
PCINVENTROT                      QTRESERV3  NUMBER(22,8)                              Quantidade de estoque reservado no momento da contagem.            OPERACIONAL                        —
PCINVENTROT                     QTINDENIZ1  NUMBER(22,8)                              Quantidade de estoque em avaria no momento da contagem.            OPERACIONAL                        —
PCINVENTROT                     QTINDENIZ2  NUMBER(22,8)                              Quantidade de estoque em avaria no momento da contagem.            OPERACIONAL                        —
PCINVENTROT                     QTINDENIZ3  NUMBER(22,8)                              Quantidade de estoque em avaria no momento da contagem.            OPERACIONAL                        —
PCINVENTROT        ZERARESTOQUESEMCONTAGEM   VARCHAR2(1)                                              Zerar estoque dos produtos sem contagem            OPERACIONAL                        —
PCINVENTROT                       TIPOCONT   VARCHAR2(1)                                                       Tipo de contagem no inventário            OPERACIONAL                        —
PCINVENTROT                       DEPOSITO   VARCHAR2(1)                                Identifica se o registro de inventário e por depósito            OPERACIONAL                        —
PCINVENTROT                  QTESTDEPOSITO  NUMBER(22,8)                           Quantidade atual do estoque quando se iniciou o inventário            OPERACIONAL                        —
PCINVENTROT             QTESTDEPOSITOSALDO  NUMBER(22,8)                                     Quantidade total de estoque dos demais depósitos            OPERACIONAL                        —
PCINVENTROT  CONSIDERARSOMENTEPRIMEIRACONT   VARCHAR2(1)                          Flag para validar se considera somente a primeira contagem.            OPERACIONAL                        —
PCINVENTROT ATUALIZARINVENTARIOCOMAUSENCIA   VARCHAR2(1)       Flag para verificar se atualiza o inventário mesmo sem digitar todos os itens.            OPERACIONAL                        —
PCINVENTROT ZERARESTOQUESEMCONTATUALIZACAO   VARCHAR2(1) Flag para verificar se permite zerar estoque na ausência de contagem na atualização.            OPERACIONAL                        —
PCINVENTROT            EDITARCENTRODECUSTO   VARCHAR2(1)                               Flag para verificar se permite editar centro de custo.            OPERACIONAL                        —
PCINVENTROT            HISTORICOLANCAMENTO VARCHAR2(200)                                                            Histórico de lançamentos.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*