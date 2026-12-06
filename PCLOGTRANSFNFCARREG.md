# 📊 Tabela: PCLOGTRANSFNFCARREG

### Estrutura de Colunas e Restrições

             Tabela         Coluna  Tipo/Tamanho                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGTRANSFNFCARREG        NUMNOTA  NUMBER(10,0)                                    Indica o número da nota.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG    NUMCARATUAL  NUMBER(10,0)                      Indica o número do carregamento atual.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG NUMCARANTERIOR  NUMBER(10,0)                   Indica o número do carregamento anterior.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG  NUMTRANSVENDA  NUMBER(10,0)                         Indica o número da transição da NF.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG       DTTRANSF          DATE                     Indica a data de transferência das NFs.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG   MOTIVOTRANSF VARCHAR2(200)                   Indica o motivo da transferência das NFs.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG  CODFILIALORIG   VARCHAR2(2)                           Indica o código da filial origem.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG  CODFILIALDEST   VARCHAR2(2)                          Indica o código da filial destino.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG         NUMPED  NUMBER(10,0)                      Indica o número do pedido transferido.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG  CODFUNCTRANSF   NUMBER(8,0) Indica o código do funcionário que efetuou a transferência.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG      CODMOTIVO   NUMBER(4,0)                 Indica o código do motivo de transferência.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG        MAQUINA  VARCHAR2(80)        Nome da máquina na rede que efetuou a transferência.            OPERACIONAL                        —
PCLOGTRANSFNFCARREG    IDSOFITVIEW  VARCHAR2(10)                      Indica o código da viagem na SofitView            OPERACIONAL                        —
PCLOGTRANSFNFCARREG     OBSERVACAO VARCHAR2(200)               Indica a observação da transferência das NFs.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*