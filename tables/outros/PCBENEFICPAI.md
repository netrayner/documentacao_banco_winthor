# 📊 Tabela: PCBENEFICPAI

> **Descrição (Oracle):** abela de Itens da Ordem de Beneficiamento (

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido de produto acabado | CHAVE PRIMÁRIA (PK) | [PCBENEFICPAC](PCBENEFICPAC.md) |
| CODPROD | NUMBER(10,0) | Código do produto acabado | CHAVE PRIMÁRIA (PK) | [PCPRODUT](../core/PCPRODUT.md) |
| NUMSEQ | NUMBER(5,0) | Número sequencial dos itens | CHAVE PRIMÁRIA (PK) | — |
| QTAPRODUZIR | NUMBER(18,6) | Quantidade de produtos a produzir | OPERACIONAL | — |
| CUSTOUNIDADE | NUMBER(18,6) | Preço base da unidade do produto | OPERACIONAL | — |
| QTPRODUZIDA | NUMBER(18,6) | Quantidade já produzida do produto | OPERACIONAL | — |
| VLDESCONTO | NUMBER(18,6) | Valor do desconto comercial | OPERACIONAL | — |
| PERCDESCONTO | NUMBER(12,4) | Percentual do desconto comercial | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Valor do suframa | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | Percentual do suframa | OPERACIONAL | — |
| VLFRETE | NUMBER(18,6) | Valor do frete | OPERACIONAL | — |
| PERCFRETE | NUMBER(12,4) | Percentual do frete | OPERACIONAL | — |
| BASEIPI | NUMBER(18,6) | Base do ipi | OPERACIONAL | — |
| VLIPIKG | NUMBER(18,6) | Valor do ipi por kilo | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor do ipi | OPERACIONAL | — |
| PERCIPI | NUMBER(12,4) | Percentual do ipi | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Valor do seguro | OPERACIONAL | — |
| PERCSEGURO | NUMBER(12,4) | Percentual do seguro | OPERACIONAL | — |
| VLDESPDENTRONF | NUMBER(18,6) | Valor das despesas dentro da nota | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(12,4) | Percentual das despesas dentro da nota | OPERACIONAL | — |
| BASEST | NUMBER(18,6) | Base do st nf | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor do st nf | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Percentual do st nf | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | Tipo de calculo do st | OPERACIONAL | — |
| APLICPERCIVAPAUTA | VARCHAR2(1) | Determina se o valor de iva será agregado no valor da pauta. | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplicar redução base iva preço líquido | OPERACIONAL | — |
| USAPMCBASEST | VARCHAR2(1) | Indica se usa PMC base st | OPERACIONAL | — |
| VLPAUTA | NUMBER(18,6) | Valor da pauta de st | OPERACIONAL | — |
| PERCALIQINT | NUMBER(12,4) | Alíquota interna do st | OPERACIONAL | — |
| PERCALIQEXT | NUMBER(12,4) | Alíquota externa do st | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Alíquota de iva | OPERACIONAL | — |
| PERCMVAORIG | NUMBER(12,4) | Alíquota de iva original | OPERACIONAL | — |
| PERCCARGATRIBMEDIA | NUMBER(12,4) | Percentual de carga tributária média, utilizado no SEFAZ MT para calculo da substituição tributária | OPERACIONAL | — |
| REDBASEIVA | NUMBER(12,4) | Alíquota de redução do iva | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(12,4) | Alíquota de redução da alíquota externa | OPERACIONAL | — |
| PERCALIQEXTGUIA | NUMBER(12,4) | Alíquota externa guia | OPERACIONAL | — |
| PERCICMSFRETEFOBST | NUMBER(12,4) | Alíquota de icms frete fob | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Valor adicional base de calculo st | OPERACIONAL | — |
| PERCREDPMC | NUMBER(12,4) | Alíquota de redução do pmc | OPERACIONAL | — |
| PRECOMAXCONSUM | NUMBER(18,6) | Indica o preço máximo ao consumidor | OPERACIONAL | — |
| PAUTAICMS | NUMBER(18,6) | Valor da pauta de icms | OPERACIONAL | — |
| BASEICMS | NUMBER(18,6) | Base do icms | OPERACIONAL | — |
| VLICMS | NUMBER(18,6) | Valor do icms | OPERACIONAL | — |
| ALIQICMS | NUMBER(12,4) | Alíquota de icms | OPERACIONAL | — |
| ALIQICMSRED | NUMBER(12,4) | Alíquota de redução do icms | OPERACIONAL | — |
| VLCREDICMS | NUMBER(18,6) | Valor do crédito de icms | OPERACIONAL | — |
| PERCREDICMS | NUMBER(12,4) | Percentual do crédito de icms | OPERACIONAL | — |
| VLPAUTAIPI | NUMBER(18,6) | Valor da pauta de ipi | OPERACIONAL | — |
| BASECREDPRESUMIDO | NUMBER(18,6) | Base do crédito presumido de icms | OPERACIONAL | — |
| PERCCREDICMPRESUMIDO | NUMBER(12,4) | Percentual do crédido presumido | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(18,6) | Valor do crédito presumido | OPERACIONAL | — |
| VLDESCICMSDIF | NUMBER(18,6) | Valor do icms diferido | OPERACIONAL | — |
| PERCDESCICMSDIF | NUMBER(12,4) | Percentual do icms diferido | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Indica se gera base de pis/cofins sem alíquota | OPERACIONAL | — |
| VLPAUTAPISCOFINS | NUMBER(18,6) | Valor da pauta de pis/cofins | OPERACIONAL | — |
| VLCREDPIS | NUMBER(18,6) | Valor do crédito de pis | OPERACIONAL | — |
| VLCREDCOFINS | NUMBER(18,6) | Valor do crédito de cofins | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | Alíquota de crédito de pis | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Alíquota de crédito de cofins | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(18,6) | Base de pis/cofins | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Código cst de pis/cofins | OPERACIONAL | — |
| PRECOMERCADORIA | NUMBER(18,6) | Preço da mercadoria | OPERACIONAL | — |
| CODFISCAL | NUMBER(10,0) | Código fiscal do produto | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação tributária do produto | OPERACIONAL | — |
| CALCCREDIPI | VARCHAR2(1) | Indica se deduz o crédito de ipi no produto | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(1) | Código da origem da mercadoria | OPERACIONAL | — |
| CODMOTIVOICMSDESONERADO | VARCHAR2(2) | Código do motivo desoneração icms | OPERACIONAL | — |
| VLICMSDESONERACAO | NUMBER(18,6) | Valor do icms desonerado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
