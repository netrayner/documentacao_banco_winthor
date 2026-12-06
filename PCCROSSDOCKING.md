# 📊 Tabela: PCCROSSDOCKING

### Estrutura de Colunas e Restrições

        Tabela        Coluna Tipo/Tamanho                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCROSSDOCKING       CODPROD  NUMBER(6,0)                                                     Sem descrição            OPERACIONAL                        —
PCCROSSDOCKING        CODCLI  NUMBER(6,0)                                                     Sem descrição            OPERACIONAL                        —
PCCROSSDOCKING            QT NUMBER(20,8)                                                     Sem descrição            OPERACIONAL                        —
PCCROSSDOCKING      NUMBONUS  NUMBER(6,0)                                                     Sem descrição            OPERACIONAL                        —
PCCROSSDOCKING   CODENDERECO NUMBER(10,0)                  Indica o código do endereço reservado.            OPERACIONAL                        —
PCCROSSDOCKING       NUMLOTE VARCHAR2(15)                                                     Sem descrição            OPERACIONAL                        —
PCCROSSDOCKING    DESPACHADO  VARCHAR2(1)                                                     Sem descrição            OPERACIONAL                        —
PCCROSSDOCKING NUMTRANSVENDA NUMBER(10,0)                                                     Sem descrição            OPERACIONAL                        —
PCCROSSDOCKING           BOX  NUMBER(6,0)                                                     Sem descrição            OPERACIONAL                        —
PCCROSSDOCKING    CODFUNCGER  NUMBER(8,0) Indica o código do funcionário gerador da movimentação.            OPERACIONAL                        —
PCCROSSDOCKING          DATA         DATE                          Indica a data da movimentação.            OPERACIONAL                        —
PCCROSSDOCKING       DTFIMOS         DATE                    Indica a data e hora da finalização.            OPERACIONAL                        —
PCCROSSDOCKING  DTINTEGRACAO         DATE                                         Data Integração            OPERACIONAL                        —
PCCROSSDOCKING        NUMPED NUMBER(10,0)                                       Número do pedido.            OPERACIONAL                        —
PCCROSSDOCKING       POSICAO      CHAR(1)        Posição da reserva. P = Pendente, C = Confirmado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*