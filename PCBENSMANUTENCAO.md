# 📊 Tabela: PCBENSMANUTENCAO

### Estrutura de Colunas e Restrições

          Tabela              Coluna  Tipo/Tamanho                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBENSMANUTENCAO       CODMANUTENCAO   NUMBER(6,0)                                               Indica o código da manutenção.    CHAVE PRIMÁRIA (PK)                        —
PCBENSMANUTENCAO      DESCMANUTENCAO VARCHAR2(100)                                               Indica a descricao manutenção.            OPERACIONAL                        —
PCBENSMANUTENCAO           CODFILIAL   VARCHAR2(2)                                                   Indica o código da filial.            OPERACIONAL                        —
PCBENSMANUTENCAO        NUMTRANSACAO  NUMBER(10,0)                                                Indica o número da transação.            OPERACIONAL                        —
PCBENSMANUTENCAO       TIPOTRANSACAO   VARCHAR2(2)                                                  Indica o tipo da transação.            OPERACIONAL                        —
PCBENSMANUTENCAO             CODPROD   NUMBER(6,0)                                                      Indica o código do bem.            OPERACIONAL                        —
PCBENSMANUTENCAO     LOCALMANUTENCAO  VARCHAR2(80)                                                Indica o local da manutenção.            OPERACIONAL                        —
PCBENSMANUTENCAO      RESPMANUTENCAO  VARCHAR2(40)                                        Indica o responsavel pela manutenção.            OPERACIONAL                        —
PCBENSMANUTENCAO   SUSPBEMMANUTENCAO   VARCHAR2(1)                                 Indica se suspende bem durante a manutenção.            OPERACIONAL                        —
PCBENSMANUTENCAO           DATASAIDA          DATE                                      Indica a data da saida para manutenção.            OPERACIONAL                        —
PCBENSMANUTENCAO     DATAPREVRETORNO          DATE                          Indica a data da previsao de retorno da manutenção.            OPERACIONAL                        —
PCBENSMANUTENCAO         DATARETORNO          DATE                                      Indica a data do retorno da manutenção.            OPERACIONAL                        —
PCBENSMANUTENCAO     NUMORDEMSERVICO  VARCHAR2(20)                                         Indica o número da ordem de serviço.            OPERACIONAL                        —
PCBENSMANUTENCAO SEQBENSPATRIMONIAIS  NUMBER(10,0)                                            Sequência do bem individualizado.            OPERACIONAL                        —
PCBENSMANUTENCAO        CODSUSPENSAO   NUMBER(6,0)                                                Indica o código da suspensão.            OPERACIONAL                        —
PCBENSMANUTENCAO        ROTINAINSERT VARCHAR2(100)                 Registra o código de rotina e versão que inseriu o registro.            OPERACIONAL                        —
PCBENSMANUTENCAO        ROTINAUPDATE VARCHAR2(100) Registra o código de rotina e versão que fez a ultima alteração no registro.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*