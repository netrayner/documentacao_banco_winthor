# 📊 Tabela: PCDESDRECEBIMENTOFV

### Estrutura de Colunas e Restrições

             Tabela                        Coluna Tipo/Tamanho                                                                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDESDRECEBIMENTOFV         NUMTRANSVENDA_PCPREST NUMBER(10,0)                                                                      Número transação de venda do título no contas a receber            OPERACIONAL                        —
PCDESDRECEBIMENTOFV                 PREST_PCPREST  VARCHAR2(2)                                                                                      Prestação do título no contas a receber            OPERACIONAL                        —
PCDESDRECEBIMENTOFV NUMTRANSVENDA_PCRECEBIMENTOFV NUMBER(10,0)                                                                  Número transação de venda no recebimento do força de vendas            OPERACIONAL                        —
PCDESDRECEBIMENTOFV         PREST_PCRECEBIMENTOFV  VARCHAR2(2)                                                                        Prestação do título no recebimento do força de vendas            OPERACIONAL                        —
PCDESDRECEBIMENTOFV         DESDOBRAMENTOEFETUADO  VARCHAR2(1)                                                           INDICA SE O DESDOBRAMENTO FOI APLICADO NA PCPREST (S = SIM, N=NAO)            OPERACIONAL                        —
PCDESDRECEBIMENTOFV      SEQUENCIAL_DESDOBRAMENTO  NUMBER(8,0) CODIGO DE IDENTICAÇÃO (SEQUENCIAL) DA OPERAÇÃO, SE FOI ENVOLVIDO VARIOS TITULOS, TODOS ELES DEVEM TER O MESMO IDENTIFICADOR.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*