# 📊 Tabela: PCSUGESTAOCOMPRAI

### Estrutura de Colunas e Restrições

           Tabela                  Coluna  Tipo/Tamanho                                                                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUGESTAOCOMPRAI             NUMSUGESTAO  NUMBER(10,0)                                                                                O número da sugestão gerada.    CHAVE PRIMÁRIA (PK)                        —
PCSUGESTAOCOMPRAI                 CODPROD   NUMBER(9,0)                                                          Código do produto para qual foi gerada a sugestão.    CHAVE PRIMÁRIA (PK)                        —
PCSUGESTAOCOMPRAI              QTSUGERIDA  NUMBER(18,6)                                                                            Quantidade gerada pela sugestão.            OPERACIONAL                        —
PCSUGESTAOCOMPRAI                QTPEDIDO  NUMBER(18,6)                                                                                Quantidade gerada no pedido.            OPERACIONAL                        —
PCSUGESTAOCOMPRAI                  NUMPED  NUMBER(10,0)                                                         Número do pedido de compra gerado no processamento.            OPERACIONAL                        —
PCSUGESTAOCOMPRAI                     OBS VARCHAR2(200) Observação será o campo onde será gravado o motivo de não geração do pedido de compra para o item sugerido.            OPERACIONAL                        —
PCSUGESTAOCOMPRAI                  STATUS   VARCHAR2(1)                                  "Status da sugestão G - Gerado S - Sugerido  C - Cancelado P - Pendente ".            OPERACIONAL                        —
PCSUGESTAOCOMPRAI CODUSUARIOPROCESSAMENTO   NUMBER(8,0)                                        Código o usuário responsável pelo processamento do pedido de compra.            OPERACIONAL                        —
PCSUGESTAOCOMPRAI       DATAPROCESSAMENTO          DATE                                                        Data do processamento e geração do pedido de compra.            OPERACIONAL                        —
PCSUGESTAOCOMPRAI  CODUSUARIOCANCELAMENTO   NUMBER(8,0)                                                  Código do usuário responsável pelo cancelamento do pedido.            OPERACIONAL                        —
PCSUGESTAOCOMPRAI      PCOMPRALIQSUGERIDO  NUMBER(18,6)                                                                                      Preço Compra Liq. Sug.    CHAVE PRIMÁRIA (PK)                        —
PCSUGESTAOCOMPRAI               LOTELICIT  VARCHAR2(10)                                                                                           Lote da licitação            OPERACIONAL                        —
PCSUGESTAOCOMPRAI         NUMEROITEMLICIT   NUMBER(9,0)                                                                                       Número item licitação            OPERACIONAL                        —
PCSUGESTAOCOMPRAI        PERCICMSDIFERIDO  NUMBER(12,4)                                                                                                         Sem descrição            OPERACIONAL                        —
PCSUGESTAOCOMPRAI             PERCREDICMS  NUMBER(12,4)                                                                                                         Sem descrição            OPERACIONAL                        —
PCSUGESTAOCOMPRAI                  PERICM  NUMBER(12,4)                                                                                                         Sem descrição            OPERACIONAL                        —
PCSUGESTAOCOMPRAI              PERCICMRED  NUMBER(12,4)                                                                                                         Sem descrição            OPERACIONAL                        —
PCSUGESTAOCOMPRAI               PESOLIQDI  NUMBER(12,6)                                                                                                         Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*