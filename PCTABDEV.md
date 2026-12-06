# 📊 Tabela: PCTABDEV

### Estrutura de Colunas e Restrições

  Tabela                        Coluna Tipo/Tamanho                                                                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTABDEV                      CODDEVOL  NUMBER(4,0)                                                                                                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCTABDEV                        MOTIVO VARCHAR2(30)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCTABDEV                    PERCESTCOM  NUMBER(6,2)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCTABDEV               ESTORNACOMISSAO  VARCHAR2(1)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCTABDEV                          TIPO  VARCHAR2(2)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCTABDEV                      CODCONTA NUMBER(10,0)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCTABDEV                  CODMOTNESTLE  NUMBER(6,0)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCTABDEV            CODMOTFORNECNESTLE  NUMBER(6,0)                                                                                                                                 Sem descrição            OPERACIONAL                        —
PCTABDEV                 PERCESTCOMMOT  NUMBER(6,2) Percentual de estorno para comissão de motorista. Será aplicado só na geração do relatório de apuração de comissão para motorista.             OPERACIONAL                        —
PCTABDEV           MANTERDEBITODESCFIN  VARCHAR2(1)                                                                                    Manter o débito relativo ao desconto financeiro.            OPERACIONAL                        —
PCTABDEV                 MANTERCREDITO  VARCHAR2(1)                                                                                    Manter o débito relativo ao desconto financeiro.            OPERACIONAL                        —
PCTABDEV               BLOQUEIACLIENTE  VARCHAR2(1)                                                         Motivo da devolução determina uma possível condição de bloqueio do cliente.            OPERACIONAL                        —
PCTABDEV RETORNOVENDANAOENTREGUEAODEST  VARCHAR2(1)                                                              Define é uma operação de Retorno de Venda não entregue ao destinatário            OPERACIONAL                        —
PCTABDEV                 CODMOTDEVDORI  NUMBER(5,0)                                                                                 Código do motivo de devolução com a integração DORI            OPERACIONAL                        —
PCTABDEV                    DTMXSALTER         DATE                                                                                                                                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*