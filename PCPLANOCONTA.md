# 📊 Tabela: PCPLANOCONTA

### Estrutura de Colunas e Restrições

      Tabela                   Coluna Tipo/Tamanho                                                                                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPLANOCONTA            CODPLANOCONTA  NUMBER(5,0)                                                                                                                Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPLANOCONTA          NOME_PLANOCONTA VARCHAR2(50)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA                  MASCARA VARCHAR2(40)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA              NIVEL_ATIVO VARCHAR2(10)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA            NIVEL_PASSIVO VARCHAR2(10)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA            NIVEL_RECEITA VARCHAR2(10)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA            NIVEL_DESPESA VARCHAR2(10)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA              NIVEL_CUSTO VARCHAR2(10)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA               CONTALUCRO VARCHAR2(12)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA            CONTAPREJUIZO VARCHAR2(12)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA           CONTARESULTADO VARCHAR2(12)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA    TODACONTARECEBELANCTO      CHAR(1)                                                                                                                Sem descrição            OPERACIONAL                        —
PCPLANOCONTA  CODCONTASINTETICAFORNEC VARCHAR2(20) Indica grupo de fornecedores no plano de contas do contábil, para fins de integração e utilização da rotina 2124.             OPERACIONAL                        —
PCPLANOCONTA   UTILIZA_PLANOCONTASPED  VARCHAR2(1)                                                                   Indica se utiliza o plano de contas referencial.            OPERACIONAL                        —
PCPLANOCONTA CODCONTASINTETICACLIENTE VARCHAR2(20)                                                                                  Indica a conta sintética cliente.            OPERACIONAL                        —
PCPLANOCONTA     CODCONTASINTETICARCA VARCHAR2(20)                                                                          Código da Conta Contábil Sintética do RCA            OPERACIONAL                        —
PCPLANOCONTA        TIPOPLANOCONTAREF  VARCHAR2(2)                                                                                   Indica o tipo do plano de contas            OPERACIONAL                        —
PCPLANOCONTA  UTILIZACONTAUNICAFORNEC  VARCHAR2(1)                       Determina se plano de conta utiliza uma conta para cada fornecedor ou somente uma para todos            OPERACIONAL                        —
PCPLANOCONTA UTILIZACONTAUNICACLIENTE  VARCHAR2(1)                          Determina se plano de conta utiliza uma conta para cada cliente ou somente uma para todos            OPERACIONAL                        —
PCPLANOCONTA     UTILIZACONTAUNICARCA  VARCHAR2(1)                              Determina se plano de conta utiliza uma conta para cada RCA ou somente uma para todos            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*