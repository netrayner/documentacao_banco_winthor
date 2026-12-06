# 📊 Tabela: PCMOVCRFOR

### Estrutura de Colunas e Restrições

    Tabela                   Coluna Tipo/Tamanho                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVCRFOR            NUMTRANSCRFOR  NUMBER(6,0)                                                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMOVCRFOR                CODFILIAL  VARCHAR2(2)                                                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMOVCRFOR                     DATA         DATE                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                CODFORNEC  NUMBER(6,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                TIPOVERBA  VARCHAR2(1)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                    VALOR NUMBER(18,6)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                     TIPO  VARCHAR2(1)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR               HISTORICO1 VARCHAR2(80)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR               HISTORICO2 VARCHAR2(80)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR               HISTORICO3 VARCHAR2(80)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR               HISTORICO4 VARCHAR2(80)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                 NUMVERBA  NUMBER(8,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                NUMPEDIDO  NUMBER(8,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                  VLSALDO NUMBER(16,2)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                     HORA  NUMBER(2,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                   MINUTO  NUMBER(2,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                  CODFUNC  NUMBER(8,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                 DTCONCIL         DATE                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR              CONCILIACAO  VARCHAR2(2)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                DTESTORNO         DATE                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR              NUMTRANSEST  NUMBER(8,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR            VLSALDOCONCIL NUMBER(14,2)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                 SALDOTMP NUMBER(14,2)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR            CODBANCOBAIXA  NUMBER(4,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR            CODMOEDABAIXA  VARCHAR2(4)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                  NUMLANC  NUMBER(8,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR     NUMTRANSENTDEVFORNEC NUMBER(10,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR              NUMTRANSENT NUMBER(10,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR                 CODCONTA NUMBER(10,0)                          Indica a rotina de lançamento.             OPERACIONAL                        —
PCMOVCRFOR               ROTINALANC  NUMBER(6,0)                                                      Sem descrição            OPERACIONAL                        —
PCMOVCRFOR               CODFUNCCAN  NUMBER(8,0)             Indica o código do funcionário que cancelou.            OPERACIONAL                        —
PCMOVCRFOR             CODTIPOVERBA NUMBER(10,0)                       Indica o código do tipo de verba.             OPERACIONAL                        —
PCMOVCRFOR                   ORIGEM  VARCHAR2(1)                  Indica a origem do lançamento da verba.            OPERACIONAL                        —
PCMOVCRFOR            DTCOMPETENCIA         DATE  Data de competência da conciliação de baixa de verbas.             OPERACIONAL                        —
PCMOVCRFOR                   DTPAGO         DATE                           Gravar data de pagamento verba            OPERACIONAL                        —
PCMOVCRFOR               LANCAVULSO  VARCHAR2(1)                                        Lançamento avulso            OPERACIONAL                        —
PCMOVCRFOR           CODFORNECPRINC  NUMBER(6,0)                  Indica o código principal no fornecedor            OPERACIONAL                        —
PCMOVCRFOR                EQUIPLANC VARCHAR2(64)                          Máquina de inclusão do registro            OPERACIONAL                        —
PCMOVCRFOR                 FUNCLANC VARCHAR2(30)                    Usuário da rede inclusão do resgistro            OPERACIONAL                        —
PCMOVCRFOR                ROTINACAD VARCHAR2(48)                               Nome da rotina de inclusão            OPERACIONAL                        —
PCMOVCRFOR      NUMTRANSCRFORORIGEM  NUMBER(6,0)             Numero de transação do conta corrente origem            OPERACIONAL                        —
PCMOVCRFOR            DESCFINAVULSO  VARCHAR2(1)   Define se o lançamento avulso é de desconto financeiro            OPERACIONAL                        —
PCMOVCRFOR                 BAIXADNI  VARCHAR2(1)                           Identificador de baixa por DNI            OPERACIONAL                        —
PCMOVCRFOR CODCONTAFUNDOMULTIFILIAL NUMBER(10,0) Campo para gravar o codigo da conta do fundo multifilial            OPERACIONAL                        —
PCMOVCRFOR             CODCOMPRADOR  NUMBER(8,0)                 Campo para gravaro o código do comprador            OPERACIONAL                        —
PCMOVCRFOR                  DATALOG         DATE            Campo para gravar data e hora da movimentação            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*