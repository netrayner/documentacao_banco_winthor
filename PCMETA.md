# 📊 Tabela: PCMETA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| TIPOMETA | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| VLVENDAPREV | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| QTVENDAPREV | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| QTPESOPREV | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| MIXPREV | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| CLIPOSPREV | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| VOLUMEPREV | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| CODPROMOCAO | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CLICADPREV | NUMBER(10,4) | Indica a meta de clientes cadastrados. | OPERACIONAL | — |
| MARGEMPREV | NUMBER(8,4) | Indica o percentual lucro meta. | OPERACIONAL | — |
| EFETIVIDADEPREV | NUMBER(12,6) | Indica meta de efetividade. | OPERACIONAL | — |
| EFETIVIDADEZEROPREV | NUMBER(12,6) | Indica meta sem efetividade (resto ou desconto de meta. | OPERACIONAL | — |
| EFETIVIDADESEM1PREV | NUMBER(12,6) | Indica a meta de efetividade com 1 semana. | OPERACIONAL | — |
| EFETIVIDADESEM2PREV | NUMBER(12,6) | Indica a efetividade 2 semanas(quinzenal). | OPERACIONAL | — |
| EFETIVIDADESEM3PREV | NUMBER(12,6) | Indica a meta de efetividade com 3 semanas. | OPERACIONAL | — |
| EFETIVIDADESEM4PREV | NUMBER(12,6) | Indica a efetividade 4 semanas(semanal). | OPERACIONAL | — |
| PEDIDOSPREV | NUMBER(8,4) | Indica a meta de pedidos/dia. | OPERACIONAL | — |
| QTMEDIAITENS | NUMBER(8,4) | Indica a meta de média de itens por pedido. | OPERACIONAL | — |
| VLMEDIOITEM | NUMBER(12,6) | Indica a meta de valor médio de item. | OPERACIONAL | — |
| VLMEDIOPEDIDO | NUMBER(12,2) | Indica a meta de valor médio de pedido. | OPERACIONAL | — |
| VLMEDIOPEDIDOSDIA | NUMBER(12,2) | Indica a meta de valor médio de pedidos/dia. | OPERACIONAL | — |
| DESCVLVENDAPREV | NUMBER(7,4) | Indica o % desconto na meta de valor de venda. | OPERACIONAL | — |
| QTMETROSPREV | NUMBER(12,6) | Indica a quantidade de metros previstos. | OPERACIONAL | — |
| PERVLDEVOLPREV | NUMBER(8,4) | Indica o percentual de devolução esperado. | OPERACIONAL | — |
| PERINADIMPPREV | NUMBER(8,4) | Indica o percentual de inadimplência. | OPERACIONAL | — |
| VLMINVENDAPOS | NUMBER(10,2) | Indica o valor mínimode venda. | OPERACIONAL | — |
| PRAZOMEDIOPREV | NUMBER(4,0) | Indica o prazo médio esperado. | OPERACIONAL | — |
| PRECOMEDIOPREV | NUMBER(18,6) | Indica o preço médio esperado. | OPERACIONAL | — |
| PRECOMEDIOKGPREV | NUMBER(18,6) | Indica o preço médio/Kg esperado. | OPERACIONAL | — |
| QTVENDAINVESTPREV | NUMBER(20,6) | Indica a meta de quant. venda por cliente. | OPERACIONAL | — |
| VLVENDAINVESTPREV | NUMBER(14,2) | Indica a meta de valor venda por cliente investimento. | OPERACIONAL | — |
| QTVENDAFOCOPREV | NUMBER(20,6) | Indica a meta de quant. venda por cliente foco. | OPERACIONAL | — |
| VLVENDAFOCOPREV | NUMBER(14,2) | Indica a meta de valor venda por cliente foco. | OPERACIONAL | — |
| PERQTDEVOLPREV | NUMBER(8,4) | Indica o percentual de quant. devolvida esperado. | OPERACIONAL | — |
| MEDIAITENSCLIPREV | NUMBER(6,2) | Indica a média de itens/cliente esperada. | OPERACIONAL | — |
| EFETIVIDADEDIARIA | NUMBER(12,6) | Indica a freqüência de visita diária esperada. | OPERACIONAL | — |
| EFETIVIDADEBISSEMANAL | NUMBER(12,6) | Indica a freqüência de visita bissemanal esperada. | OPERACIONAL | — |
| SEGURADA | VARCHAR2(1) | Indica carga segurada. | OPERACIONAL | — |
| PERCLIPOSPREV | NUMBER(6,2) | Percentual de clientes positivados. | OPERACIONAL | — |
| QTDCLIENTESATIVO | NUMBER(12,4) | Qtd. De clientes ativos na data da inclusão. | OPERACIONAL | — |
| AMORTIZACAOEFETIVIDADE | NUMBER(12,6) | Percentual lançado para amortizar carteira efetividade semanal. | OPERACIONAL | — |
| PERVLDESCONTOPREV | NUMBER(8,4) | Percentual de desconto previsto. | OPERACIONAL | — |
| MIXMEDIOPREV | NUMBER(10,4) | Quantidade do mix medio previsto. | OPERACIONAL | — |
| ROTINALANC | NUMBER(6,0) | Rotina lançamento. | OPERACIONAL | — |
| CODIGO2 | NUMBER(8,0) | Indica o segundo código da meta relacionada. | CHAVE PRIMÁRIA (PK) | — |
| PERCRATEIO | NUMBER(8,4) | Percentual de rateio entre RCA. | OPERACIONAL | — |
| CODMETAC | NUMBER(8,0) | Indica o valor da chave da tabela PCMETAC | OPERACIONAL | — |
| EFETIVIDADESEM5PREV | NUMBER(12,6) | Indica a efetividade 5 semanas(semanal). | OPERACIONAL | — |
| LITRAGEM | NUMBER(18,6) | Indica a meta de litragem vendida | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
