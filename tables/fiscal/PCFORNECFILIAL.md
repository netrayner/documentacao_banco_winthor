# 📊 Tabela: PCFORNECFILIAL

> **Descrição (Oracle):** Tributação de fornecedor por filial

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNEC | NUMBER(6,0) | Codigo fornecedor. | CHAVE PRIMÁRIA (PK) | [PCFORNEC](../core/PCFORNEC.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial. | CHAVE PRIMÁRIA (PK) | — |
| PERPIS | NUMBER(12,4) | Percentual de PIS. | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | Percentual de COFINS. | OPERACIONAL | — |
| CODSITTRIBPISCOFINSCONHEC | NUMBER(3,0) | Código ST PIS/COFINS. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data cadastro. | OPERACIONAL | — |
| GERABASEPISCOFINSSEMALIQ | VARCHAR2(1) | Defina se deve gerar base de PIS/CONFINS mesmo quando não for informado aliquotas de PIS/CONFINS | OPERACIONAL | — |
| PERCFRETEFOB | NUMBER(18,6) | % de frete FOB para o fornecedor na filial. | OPERACIONAL | — |
| VLFRETEPORKG | NUMBER(18,6) | Valor do frete FOB por KG para o fornecedor na filial. | OPERACIONAL | — |
| PRAZOENTREGA | NUMBER(4,0) | Prazo de entrega do Fornecedor | OPERACIONAL | — |
| CONSPEDAGIOICMSFRETEFOB | VARCHAR2(1) | Cons. Pedágio na Base ICMS frete FOB | OPERACIONAL | — |
| CONSPEDAGIOPISCOFINSFRETEFOB | VARCHAR2(1) | Cons. Pedágio na Base PIS/COFINS frete FOB | OPERACIONAL | — |
| TIPOFRETE | VARCHAR2(1) | Tipo de frete | OPERACIONAL | — |
| PERCFRETECIF | NUMBER(18,6) | Percentual de frete CIF | OPERACIONAL | — |
| DEDUZIRSUFRAMABCSTALIQ1 | VARCHAR2(1) | Deduzir Suframa Base ST Aliquota Interna | OPERACIONAL | — |
| UTILIZADESCCALCST | VARCHAR2(1) | Utiliza Descontos para Cálculo do ST | OPERACIONAL | — |
| CONSIPICALCBASEST | VARCHAR2(1) | Considera IPI Calc. Base ST | OPERACIONAL | — |
| CALCSTGUIAALIQEXT | VARCHAR2(1) | Indica se calcula ST guia alíquota externa | OPERACIONAL | — |
| USAPERCICMSNAALIQEXTST | VARCHAR2(1) | Considera frete FOB para o calculo do ICMS antecipado | OPERACIONAL | — |
| SOMAFRETEFOBNOSTFORANF | VARCHAR2(1) | Soma frete FOB no ST Guia | OPERACIONAL | — |
| UTILIZAOUTDESPNFBASEST | VARCHAR2(1) | Utiliza Outros Despesas NF + Seguro Base ST | OPERACIONAL | — |
| CONSFRETEFOBBASESTNF | VARCHAR2(1) | Considera Frete FOB Base ST NF | OPERACIONAL | — |
| DEDUZIRSUFRAMACALCCREDPIS | VARCHAR2(1) | Deduzir Suframa Crédito PIS/COFINS | OPERACIONAL | — |
| DEDUZIRSUFRAMACALCCREDICM | VARCHAR2(1) | Deduzir Suframa Crédito ICMS | OPERACIONAL | — |
| CALCSUFRAMASOBREPLIQUIDO | VARCHAR2(1) | Deduzir Descontos p/Calc. Suframa | OPERACIONAL | — |
| UTILIZAOUTDESPCALCSUFRAMA | VARCHAR2(1) | Utiliza outras despesa para calculo do desconto SUFRAMA | OPERACIONAL | — |
| DEDUZIRSUFRAMAALIQEXT | VARCHAR2(1) | Deduzir Suframa Créd. ICMS Aliq. Ext. ST | OPERACIONAL | — |
| UTILIZAIPICALCICMS | VARCHAR2(1) | Utiliza IPI no calculo de ICMS | OPERACIONAL | — |
| UTILIZADESCCALCICMS | VARCHAR2(1) | Utiliza Descontos para Cálculo do ICMS | OPERACIONAL | — |
| UTILIZAOUTRASDESPCALCICMS | VARCHAR2(1) | Considera Outras Desp.(Selo) p/Calc. ICMS | OPERACIONAL | — |
| UTILIZAFRETECALCICMS | VARCHAR2(1) | Considera FRETE para cálculo ICMS | OPERACIONAL | — |
| CONSIPICALCBASECREPRES | VARCHAR2(1) | Considera IPI Calc. Base Créd Presumido | OPERACIONAL | — |
| DEDFRETECIFCREDPRESICMS | VARCHAR2(1) | Deduzir frete CIF para crédito presumido ICMS | OPERACIONAL | — |
| CONSFRETEFOBCALCICMSANTECIP | VARCHAR2(1) | Considera frete FOB para o calculo do ICMS antecipado. | OPERACIONAL | — |
| CONSIPICALCICMSANT | VARCHAR2(1) | Considera IPI no ICMS Antecipado | OPERACIONAL | — |
| APROVEITASTDEVFORNEC | VARCHAR2(1) | Aproveita ST NF na devolução a fornecedor | OPERACIONAL | — |
| GERACREDDIFPRECO | VARCHAR2(1) | Gera crédito diferença de preço. | OPERACIONAL | — |
| CONSOLIDARDIFPRECOVERBA | VARCHAR2(1) | Consolidar verba de diferença de preço. | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do ICMS da Base de Cálculo do Pis/Cofins | OPERACIONAL | — |
| DEDUZFUNCEPBASEPISCOFINS | VARCHAR2(1) | Deduzir valor do FUNCEP da Base de Cálculo do Pis/Cofins | OPERACIONAL | — |
| SISTCALCULODIFALIQUOTA | VARCHAR2(4) | Define o processo de diferencial de alíquota do ICMS praticado pelo fornecedor na filial,  para a rotina 3422 - Central de Compras de Consumo. | OPERACIONAL | — |
| DESTACAFRETEOUTRASDESP | VARCHAR2(1) | DESTAR O VALOR DO FRETE NO CAMPO DE OUTRAS DESPESAS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
