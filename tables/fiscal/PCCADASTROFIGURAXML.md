# 📊 Tabela: PCCADASTROFIGURAXML

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPOPESQUISAPRODUTO | VARCHAR2(5) | Tipo de pesquisa de produto. | OPERACIONAL | — |
| CFOP | VARCHAR2(4) | Código CFOP referente a figura cadastrada. | OPERACIONAL | — |
| BONIFICACAO | VARCHAR2(1) | Campo de identificação do CFOP, se é do tipo de bonificação. | OPERACIONAL | — |
| NOTAFISCALUNIDADEMASTER | VARCHAR2(1) | Nota fiscal está na unidade master. | OPERACIONAL | — |
| UTILIZAFATORCONVERSAO | VARCHAR2(1) | Utiliza fator de conversão da rotina 253. | OPERACIONAL | — |
| UTILIZAREDUCAOBASEICMS | VARCHAR2(1) | Utiliza redução de base ICMS "PARA". | OPERACIONAL | — |
| ACEITAPRODUTPROIBIDOVENDA | VARCHAR2(1) | Aceita produtos proibidos para venda. | OPERACIONAL | — |
| GRAVARCODIGOFABRICA | VARCHAR2(1) | Código de fábrica da rotina 253. | OPERACIONAL | — |
| ACEITAPRODUTOSFORALINHA | VARCHAR2(1) | Aceita produtos fora de linha. | OPERACIONAL | — |
| GERARPEDIDOCOMPRAXML | VARCHAR2(1) | Gerar pedido de compra com XML. | OPERACIONAL | — |
| CONSIDERARICMSDESOCALCSUF | VARCHAR2(1) | Considera ICMS desoneração motivo 9 cálculo SUF/REPASSE. | OPERACIONAL | — |
| ACEITAPRODPRECMOEDESTRANG | VARCHAR2(1) | Aceita produtos com precificação em moeda estrangeira. | OPERACIONAL | — |
| VALORCOTACAO | NUMBER(6,4) | Valor da cotação(moeda estrangeira). | OPERACIONAL | — |
| CARREGARTRIBPOLITCOMERC | VARCHAR2(1) | Carregar tributos/pol. Comercial fora da NF. | OPERACIONAL | — |
| CONSIDERARORIGEMCADASTRO | VARCHAR2(1) | Considerar origem da mercadoria do cadastro 238. | OPERACIONAL | — |
| TIPOENTRADA | VARCHAR2(1) | Tipo de entrada da NF. | OPERACIONAL | — |
| CODFIGXML | NUMBER(6,0) | Código identificador da figura de XML. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
