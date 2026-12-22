# 📊 Tabela: PCPPRODUTOSPROPOSTAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODEDITAL | NUMBER(9,0) | Códigoedital. | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(9,0) | Códigoproduto. | OPERACIONAL | — |
| LOTE | VARCHAR2(10) | Lote. | CHAVE PRIMÁRIA (PK) | — |
| NUMERO_ITEM | NUMBER(9,0) | Numerodoitem. | CHAVE PRIMÁRIA (PK) | — |
| TIPO_PRECO | CHAR(1) | Tipopreço. | OPERACIONAL | — |
| CUSTO_NO_EMPENHO | NUMBER(18,6) | Custonoempenho. | OPERACIONAL | — |
| EMPENHADO | CHAR(1) | Empenhado. | OPERACIONAL | — |
| GANHOU_LICITACAO | CHAR(1) | Ganhoulicitação. | OPERACIONAL | — |
| OBSERVACAO_EMPENHO | VARCHAR2(100) | Observaçãodeempenho. | OPERACIONAL | — |
| PERCENTUAL_COFINS | NUMBER(18,6) | Percentualcofins. | OPERACIONAL | — |
| PERCENTUAL_COMISSAO | NUMBER(18,6) | Percentualcomissão. | OPERACIONAL | — |
| PERCENTUAL_CONTRIBUICAO_SOCIAL | NUMBER(18,6) | Percentualcontribuiçãosocial. | OPERACIONAL | — |
| PERCENTUAL_CPMF | NUMBER(18,6) | PercentualCPMF. | OPERACIONAL | — |
| PERCENTUAL_CUSTO_FIXO | NUMBER(18,6) | Percentualcustofixo. | OPERACIONAL | — |
| PERCENTUAL_DESCONTO_COMPRA | NUMBER(18,6) | Percentualdescontocompra. | OPERACIONAL | — |
| PERCENTUAL_FRETE | NUMBER(18,6) | Percentualfrete. | OPERACIONAL | — |
| PERCENTUAL_FRETE_VENDA | NUMBER(18,6) | Percentualfretevenda. | OPERACIONAL | — |
| PERCENTUAL_ICMS_COMPRA | NUMBER(18,6) | PercentualICMScompra. | OPERACIONAL | — |
| PERCENTUAL_ICMS_VENDA | NUMBER(18,6) | PercentualICMSvenda. | OPERACIONAL | — |
| PERCENTUAL_IPI | NUMBER(18,6) | PercentualIPI. | OPERACIONAL | — |
| PERCENTUAL_IR | NUMBER(18,6) | PercentualIR. | OPERACIONAL | — |
| PERCENTUAL_LUCRO | NUMBER(18,6) | Percentualdelucro. | OPERACIONAL | — |
| PERCENTUAL_PIS | NUMBER(18,6) | PercentualPIS. | OPERACIONAL | — |
| PERCENTUAL_REPASSE_COMPRA | NUMBER(18,6) | Percentualrepassecompra. | OPERACIONAL | — |
| PERCENTUAL_RETENCAO | NUMBER(18,6) | Percentualretenção. | OPERACIONAL | — |
| PRECO_COMPRA | NUMBER(18,6) | Preçocompra. | OPERACIONAL | — |
| PRECO_INICIAL | NUMBER(18,6) | Preçoinicial. | OPERACIONAL | — |
| PRECO_MINIMO | NUMBER(18,6) | Preçominimo. | OPERACIONAL | — |
| PRECO_VENDA | NUMBER(18,6) | Preçovenda. | OPERACIONAL | — |
| QTD_ACRESCIMO_EMPENHO | NUMBER(10,0) | Quantidadeacrescimodeempenho. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
