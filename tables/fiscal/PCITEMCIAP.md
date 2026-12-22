# 📊 Tabela: PCITEMCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Código Produto | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Numero do pedido | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(6,0) | Sequencial | CHAVE PRIMÁRIA (PK) | — |
| PCOMPRA | NUMBER(18,6) | Preço de compra | OPERACIONAL | — |
| QTPEDIDA | NUMBER(20,6) | Qtde pedida de compra | OPERACIONAL | — |
| QTENTREGUE | NUMBER(20,6) | Qtde entregue | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Percentual de desconto comercial | OPERACIONAL | — |
| VLDESCONTO | NUMBER(18,6) | Valor do desconto comercial | OPERACIONAL | — |
| PERCDESC1 | NUMBER(12,4) | Percentual de desconto comercial 1 | OPERACIONAL | — |
| PERCDESC2 | NUMBER(12,4) | Percentual de desconto comercial 2 | OPERACIONAL | — |
| PERCDESC3 | NUMBER(12,4) | Percentual de desconto comercial 3 | OPERACIONAL | — |
| PERCDESC4 | NUMBER(12,4) | Percentual de desconto comercial 4 | OPERACIONAL | — |
| PERCDESC5 | NUMBER(12,4) | Percentual de desconto comercial 5 | OPERACIONAL | — |
| PERCDESC6 | NUMBER(12,4) | Percentual de desconto comercial 6 | OPERACIONAL | — |
| PERCDESC7 | NUMBER(12,4) | Percentual de desconto comercial 7 | OPERACIONAL | — |
| PERCDESC8 | NUMBER(12,4) | Percentual de desconto comercial 8 | OPERACIONAL | — |
| PERCDESC9 | NUMBER(12,4) | Percentual de desconto comercial 9 | OPERACIONAL | — |
| PERCDESC10 | NUMBER(12,4) | Percentual de desconto comercial 10 | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | Percentual de SUFRAMA | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Valor de SUFRAMA | OPERACIONAL | — |
| PLIQUIDO | NUMBER(18,6) | Preço líquido de compra | OPERACIONAL | — |
| PERCFRETE | NUMBER(12,4) | Percentual de Frete CIF | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor de Frete CIF | OPERACIONAL | — |
| PERCSEGURO | NUMBER(12,4) | Percentual Seguro | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Valor do Seguro | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(12,4) | Percentual de despesa dentro da NF | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(18,6) | Valor de despesa dentro da NF | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Valor de Pauta p/ Calc.Base IPI. | OPERACIONAL | — |
| PERIPI | NUMBER(12,4) | Percentual de IPI | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor de IPI | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Índice Valor Agregado | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,6) | Percentual redução base IVA | OPERACIONAL | — |
| VLPAUTA | NUMBER(18,6) | Valor de Pauta p/ Calc.Base ST. | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Valor adicional p/Calc.Base ST | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Base de Calculo do ST | OPERACIONAL | — |
| PERCALIQINT | NUMBER(12,4) | Alíquota de venda dentro UF Calc.ST | OPERACIONAL | — |
| PERCALIQEXT | NUMBER(12,4) | Alíquota fora da UF (NF de entrada) Calc.ST) | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(18,6) | Percentual de Redução alíquota Externa Calc.ST | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Percentual ST | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor do ST NF | OPERACIONAL | — |
| VLPAUTAICMS | NUMBER(18,6) | Valor de Pauta p/ Calc.Base do ICMS | OPERACIONAL | — |
| BASEICMS | NUMBER(18,6) | Base de Calculo do ICMS | OPERACIONAL | — |
| PERICM | NUMBER(12,4) | Alíquota de ICMS | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Alíquota de redução ICMS | OPERACIONAL | — |
| VLICMS | NUMBER(18,6) | Valor do ICMS | OPERACIONAL | — |
| PERCREDICMS | NUMBER(12,4) | Alíquota de ICMS p/ Calc.Custo. | OPERACIONAL | — |
| VLCREDICMS | NUMBER(18,6) | Valor do ICMS p/ Calc.Custo | OPERACIONAL | — |
| PERCCREDICMPRESUMIDO | NUMBER(12,4) | Alíquota de ICMS Presumido | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(18,6) | Valor do ICMS presumido | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(18,6) | Valor da Base de calculo PIS/COFINS | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Alíquota de PIS | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Valor do crédito de PIS | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Alíquota de COFINS | OPERACIONAL | — |
| VLCREDCOFINS | NUMBER(18,6) | Valor de crédito de COFINS | OPERACIONAL | — |
| OBS | VARCHAR2(500) | Observação do item. | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Código Situação tributaria PIS/COFINS | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Pauta Pis/Cofins | OPERACIONAL | — |
| APLICPERCIVAPAUTA | VARCHAR2(1) | Aplica IVA sobre o valor de Pauta | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplica Redução Base s/ Preço Líquido | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Pis/Cofins Retido | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(18,6) | Base de calculo diferencial de aliquota | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(12,4) | Percentual do diferencial de aliquota | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor do diferencial de aliquota | OPERACIONAL | — |
| PERCALIQINTICMS | NUMBER(12,4) | Percentual de alíquota interna ICMS | OPERACIONAL | — |
| PERCALIQEXTICMS | NUMBER(12,4) | Percentual de alíquota externa ICMS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
