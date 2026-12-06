# 📊 Tabela: PCBLOQUEIO

### Estrutura de Colunas e Restrições

    Tabela            Coluna Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBLOQUEIO    CODMOTBLOQUEIO  NUMBER(8,0)                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCBLOQUEIO     DTMOTBLOQUEIO         DATE                                                       Sem descrição            OPERACIONAL                        —
PCBLOQUEIO           CODPROD  NUMBER(6,0)                                                       Sem descrição            OPERACIONAL                        —
PCBLOQUEIO         CONDVENDA  NUMBER(5,0)                                                       Sem descrição            OPERACIONAL                        —
PCBLOQUEIO          CODPRACA  NUMBER(4,0)                                                       Sem descrição            OPERACIONAL                        —
PCBLOQUEIO          CODPLPAG  NUMBER(4,0)                                                       Sem descrição            OPERACIONAL                        —
PCBLOQUEIO            CODCLI  NUMBER(6,0)                                                       Sem descrição            OPERACIONAL                        —
PCBLOQUEIO         CODMOTIVO  NUMBER(6,0) Indica o código do motivo do bloqueio do pedido de venda.            OPERACIONAL                        —
PCBLOQUEIO            CODCOB  VARCHAR2(4)                     Indica o código da cobrança de venda.            OPERACIONAL                        —
PCBLOQUEIO CLIENTEMONITORADO  VARCHAR2(1)                              Indica o cliente monitorado.            OPERACIONAL                        —
PCBLOQUEIO         ORIGEMPED  VARCHAR2(1)                                   Indica a origem pedido.            OPERACIONAL                        —
PCBLOQUEIO     FRETEDESPACHO  VARCHAR2(1)                          Indica bloque por tipo de frete.            OPERACIONAL                        —
PCBLOQUEIO     MATRICULAEMPR  NUMBER(8,0)                  Código do funcionário emitente do pedido            OPERACIONAL                        —
PCBLOQUEIO       VLMAXPEDIDO NUMBER(18,6)            Campo para restringir valor maximo de pedidos.            OPERACIONAL                        —
PCBLOQUEIO          VLMAXPED NUMBER(18,6)                        Valor Maximo para pedidos de venda            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*