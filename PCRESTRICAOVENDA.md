# 📊 Tabela: PCRESTRICAOVENDA

### Estrutura de Colunas e Restrições

          Tabela           Coluna Tipo/Tamanho                                                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRESTRICAOVENDA     CODRESTRICAO NUMBER(10,0)                                                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCRESTRICAOVENDA           CODCLI  NUMBER(6,0)                                                                                                               Sem descrição            OPERACIONAL                        —
PCRESTRICAOVENDA          CODPROD  NUMBER(6,0)                                                                                                               Sem descrição            OPERACIONAL                        —
PCRESTRICAOVENDA        NUMREGIAO  NUMBER(4,0)                                                                                                               Sem descrição            OPERACIONAL                        —
PCRESTRICAOVENDA        CODFORNEC  NUMBER(6,0)                                                                                                               Sem descrição            OPERACIONAL                        —
PCRESTRICAOVENDA         CODPRACA  NUMBER(4,0)                                                                                                               Sem descrição            OPERACIONAL                        —
PCRESTRICAOVENDA          CODUSUR  NUMBER(4,0)                                                                                                               Sem descrição            OPERACIONAL                        —
PCRESTRICAOVENDA          CODATIV  NUMBER(6,0)                                                                                                               Sem descrição            OPERACIONAL                        —
PCRESTRICAOVENDA    CLASSEPRODUTO  VARCHAR2(1)                                                                                                               Sem descrição            OPERACIONAL                        —
PCRESTRICAOVENDA          CODEPTO  NUMBER(6,0)                                                                    Indica a restrição de venda por departamento.             OPERACIONAL                        —
PCRESTRICAOVENDA           CODSEC  NUMBER(6,0)                                                                           Indica a restrição de venda por seção.             OPERACIONAL                        —
PCRESTRICAOVENDA    CODSUPERVISOR  NUMBER(4,0)                                                                                            Código do Supervisor.             OPERACIONAL                        —
PCRESTRICAOVENDA           TIPOFJ  VARCHAR2(1)                                                                           Tipo do cliente (F-Física J-Jurídico).             OPERACIONAL                        —
PCRESTRICAOVENDA        CONDVENDA  NUMBER(5,0)                                                                                                     Tipo de venda            OPERACIONAL                        —
PCRESTRICAOVENDA        ORIGEMPED  VARCHAR2(1) Origem do pedido (O-Todas, T-Telemarketing, B-Balcão, R-Balcão Reserva, C-Call Center, F-Força de Vendas, W-WEB).            OPERACIONAL                        —
PCRESTRICAOVENDA        CODFILIAL  VARCHAR2(2)                                                                                                  Código da Filial            OPERACIONAL                        —
PCRESTRICAOVENDA    FRETEDESPACHO  VARCHAR2(1)                                                                                                   Frete despacho.            OPERACIONAL                        —
PCRESTRICAOVENDA VALORMINIMOVENDA NUMBER(18,6)                                                                                            Valor mínimo de venda.            OPERACIONAL                        —
PCRESTRICAOVENDA      CODAUXILIAR NUMBER(20,0)                                                                            Restrigir venda utilizando codauxiliar            OPERACIONAL                        —
PCRESTRICAOVENDA           CODCOB  VARCHAR2(4)                                                                                                Código da cobrança            OPERACIONAL                        —
PCRESTRICAOVENDA         CODPLPAG  NUMBER(4,0)                                                                                       Código do plano de pagameno            OPERACIONAL                        —
PCRESTRICAOVENDA           MOTIVO VARCHAR2(50)                                                                                      MOTIVO DA RESTRICAO DA VENDA            OPERACIONAL                        —
PCRESTRICAOVENDA         CODMARCA  NUMBER(8,0)                                                                                         Indica o código da marca.            OPERACIONAL                        —
PCRESTRICAOVENDA       DTMXSALTER         DATE                                                                                                               Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*