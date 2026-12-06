# 📊 Tabela: PCMETA

### Estrutura de Colunas e Restrições

Tabela                 Coluna Tipo/Tamanho                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMETA                 CODIGO  NUMBER(8,0)                                                             Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMETA              CODFILIAL  VARCHAR2(2)                                                             Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMETA                CODUSUR  NUMBER(4,0)                                                             Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMETA               TIPOMETA  VARCHAR2(2)                                                             Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMETA                   DATA         DATE                                                             Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMETA            VLVENDAPREV NUMBER(12,2)                                                             Sem descrição            OPERACIONAL                        —
PCMETA            QTVENDAPREV NUMBER(20,6)                                                             Sem descrição            OPERACIONAL                        —
PCMETA             QTPESOPREV NUMBER(12,2)                                                             Sem descrição            OPERACIONAL                        —
PCMETA                MIXPREV NUMBER(10,4)                                                             Sem descrição            OPERACIONAL                        —
PCMETA             CLIPOSPREV NUMBER(10,4)                                                             Sem descrição            OPERACIONAL                        —
PCMETA             VOLUMEPREV NUMBER(20,8)                                                             Sem descrição            OPERACIONAL                        —
PCMETA            CODPROMOCAO  NUMBER(6,0)                                                             Sem descrição            OPERACIONAL                        —
PCMETA             CLICADPREV NUMBER(10,4)                          Indica a meta de clientes cadastrados.            OPERACIONAL                        —
PCMETA             MARGEMPREV  NUMBER(8,4)                                 Indica o percentual lucro meta.            OPERACIONAL                        —
PCMETA        EFETIVIDADEPREV NUMBER(12,6)                                     Indica meta de efetividade.            OPERACIONAL                        —
PCMETA    EFETIVIDADEZEROPREV NUMBER(12,6)         Indica meta sem efetividade (resto ou desconto de meta.            OPERACIONAL                        —
PCMETA    EFETIVIDADESEM1PREV NUMBER(12,6)                      Indica a meta de efetividade com 1 semana.            OPERACIONAL                        —
PCMETA    EFETIVIDADESEM2PREV NUMBER(12,6)                      Indica a efetividade 2 semanas(quinzenal).            OPERACIONAL                        —
PCMETA    EFETIVIDADESEM3PREV NUMBER(12,6)                     Indica a meta de efetividade com 3 semanas.            OPERACIONAL                        —
PCMETA    EFETIVIDADESEM4PREV NUMBER(12,6)                        Indica a efetividade 4 semanas(semanal).            OPERACIONAL                        —
PCMETA            PEDIDOSPREV  NUMBER(8,4)                                   Indica a meta de pedidos/dia.            OPERACIONAL                        —
PCMETA           QTMEDIAITENS  NUMBER(8,4)                     Indica a meta de média de itens por pedido.            OPERACIONAL                        —
PCMETA            VLMEDIOITEM NUMBER(12,6)                           Indica a meta de valor médio de item.            OPERACIONAL                        —
PCMETA          VLMEDIOPEDIDO NUMBER(12,2)                         Indica a meta de valor médio de pedido.            OPERACIONAL                        —
PCMETA      VLMEDIOPEDIDOSDIA NUMBER(12,2)                    Indica a meta de valor médio de pedidos/dia.            OPERACIONAL                        —
PCMETA        DESCVLVENDAPREV  NUMBER(7,4)                  Indica o % desconto na meta de valor de venda.            OPERACIONAL                        —
PCMETA           QTMETROSPREV NUMBER(12,6)                        Indica a quantidade de metros previstos.            OPERACIONAL                        —
PCMETA         PERVLDEVOLPREV  NUMBER(8,4)                      Indica o percentual de devolução esperado.            OPERACIONAL                        —
PCMETA         PERINADIMPPREV  NUMBER(8,4)                           Indica o percentual de inadimplência.            OPERACIONAL                        —
PCMETA          VLMINVENDAPOS NUMBER(10,2)                                  Indica o valor mínimode venda.            OPERACIONAL                        —
PCMETA         PRAZOMEDIOPREV  NUMBER(4,0)                                  Indica o prazo médio esperado.            OPERACIONAL                        —
PCMETA         PRECOMEDIOPREV NUMBER(18,6)                                  Indica o preço médio esperado.            OPERACIONAL                        —
PCMETA       PRECOMEDIOKGPREV NUMBER(18,6)                               Indica o preço médio/Kg esperado.            OPERACIONAL                        —
PCMETA      QTVENDAINVESTPREV NUMBER(20,6)                      Indica a meta de quant. venda por cliente.            OPERACIONAL                        —
PCMETA      VLVENDAINVESTPREV NUMBER(14,2)          Indica a meta de valor venda por cliente investimento.            OPERACIONAL                        —
PCMETA        QTVENDAFOCOPREV NUMBER(20,6)                 Indica a meta de quant. venda por cliente foco.            OPERACIONAL                        —
PCMETA        VLVENDAFOCOPREV NUMBER(14,2)                  Indica a meta de valor venda por cliente foco.            OPERACIONAL                        —
PCMETA         PERQTDEVOLPREV  NUMBER(8,4)               Indica o percentual de quant. devolvida esperado.            OPERACIONAL                        —
PCMETA      MEDIAITENSCLIPREV  NUMBER(6,2)                       Indica a média de itens/cliente esperada.            OPERACIONAL                        —
PCMETA      EFETIVIDADEDIARIA NUMBER(12,6)                  Indica a freqüência de visita diária esperada.            OPERACIONAL                        —
PCMETA  EFETIVIDADEBISSEMANAL NUMBER(12,6)              Indica a freqüência de visita bissemanal esperada.            OPERACIONAL                        —
PCMETA               SEGURADA  VARCHAR2(1)                                          Indica carga segurada.            OPERACIONAL                        —
PCMETA          PERCLIPOSPREV  NUMBER(6,2)                             Percentual de clientes positivados.            OPERACIONAL                        —
PCMETA       QTDCLIENTESATIVO NUMBER(12,4)                    Qtd. De clientes ativos na data da inclusão.            OPERACIONAL                        —
PCMETA AMORTIZACAOEFETIVIDADE NUMBER(12,6) Percentual lançado para amortizar carteira efetividade semanal.            OPERACIONAL                        —
PCMETA      PERVLDESCONTOPREV  NUMBER(8,4)                                Percentual de desconto previsto.            OPERACIONAL                        —
PCMETA           MIXMEDIOPREV NUMBER(10,4)                               Quantidade do mix medio previsto.            OPERACIONAL                        —
PCMETA             ROTINALANC  NUMBER(6,0)                                              Rotina lançamento.            OPERACIONAL                        —
PCMETA                CODIGO2  NUMBER(8,0)                    Indica o segundo código da meta relacionada.    CHAVE PRIMÁRIA (PK)                        —
PCMETA             PERCRATEIO  NUMBER(8,4)                                 Percentual de rateio entre RCA.            OPERACIONAL                        —
PCMETA               CODMETAC  NUMBER(8,0)                       Indica o valor da chave da tabela PCMETAC            OPERACIONAL                        —
PCMETA    EFETIVIDADESEM5PREV NUMBER(12,6)                        Indica a efetividade 5 semanas(semanal).            OPERACIONAL                        —
PCMETA               LITRAGEM NUMBER(18,6)                               Indica a meta de litragem vendida            OPERACIONAL                        —
PCMETA             DTMXSALTER         DATE                                                             Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*