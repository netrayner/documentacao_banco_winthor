# 📊 Tabela: PCPEDIFVMANIF

> **Descrição (Oracle):** Tabela de itens da nota fiscal de manifesto (Força de Vendas)

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Número do pedido. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| QT | NUMBER(14,4) | Quantidade vendida. | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Preço de venda. | OPERACIONAL | — |
| BASECALCST | NUMBER(18,6) | Base de calculo ST. | OPERACIONAL | — |
| ST | NUMBER(18,6) | Valor da ST. | OPERACIONAL | — |
| PERCICM | NUMBER(12,4) | % ICMS. | OPERACIONAL | — |
| PERCBASERED | NUMBER(12,4) | % de redução base ICMS. | OPERACIONAL | — |
| BASEICMS | NUMBER(12,4) | Base de calculo de ICMS. | OPERACIONAL | — |
| CANCELADO | VARCHAR2(1) | "S" para cancelado. | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Observações do processamento. Este campo será alimentado pela PC Sistemas com críticas sobre a importação deste registro. | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração no registro | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de Inclusão no registro | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Codigo de barras do produto | OPERACIONAL | — |
| PERCIPI | NUMBER(12,4) | Percentual de IPI | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor de IPI | OPERACIONAL | — |
| SUGESTAO | VARCHAR2(1) | Informa se o item foi sugestão de venda | OPERACIONAL | — |
| CODCOMBO | NUMBER(10,0) | Código do Combo | OPERACIONAL | — |
| DTABERTURAPEDPALM | DATE | Data de abertura do pedido. | OPERACIONAL | — |
| CGCENT | VARCHAR2(18) | CGC do Cliente. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do RCA. | OPERACIONAL | — |
| CODPRODTROCA | NUMBER(6,0) | Código do produto que está sendo entregue ao cliente. | OPERACIONAL | — |
| QTTROCA | NUMBER(20,6) | Quantidade de itens trocados. | OPERACIONAL | — |
| DTVALPROD | DATE | Data de validade do produto que está sendo recolhido. | OPERACIONAL | — |
| DTVALPRODTROCA | DATE | Data de validade do novo produto entregue. | OPERACIONAL | — |
| CODINDENIZ | NUMBER(10,0) | Código da indenizacao gravada na PCINDCFV. | OPERACIONAL | — |
| AVARIA | VARCHAR2(1) | Indica se item está avariado, utilizado pelo processo de troca. | OPERACIONAL | — |
| CODAUXILIARTROCA | NUMBER(20,0) | Codigo de barras do produto a ser recolhido. | OPERACIONAL | — |
| VLOUTROS | NUMBER(18,6) | Valor de outras despesas | OPERACIONAL | — |
| TIPOCOMBO | VARCHAR2(1) | Identifica se o compo 'A - Ativando campanha ' ou 'C - Combo Contínuo' | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Valor da base de calculo do Fundo de Combate a Pobreza | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Valor de base de calculo do Fundo de Combate a Pobreza ST | OPERACIONAL | — |
| VLBCFCPSTRET | NUMBER(18,6) | Valor da base de calculo do FCP retido anteriormente por ST | OPERACIONAL | — |
| PERFCPSTRET | NUMBER(12,4) | Percentual do FCP retido anteriormente por Substituição Tributaria | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FCP retido por Substituição Tributária | OPERACIONAL | — |
| PERFCPSN | NUMBER(12,4) | Aliquota aplicável de cálculo do crédito(SIMPLES NACIONAL) | OPERACIONAL | — |
| VLCREDFCPICMSSN | NUMBER(18,6) | Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL) | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor Fecp. | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(18,6) | Valor Acrescimo FUNCEP | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(12,4) | Percentual Acrescimo FUNCEP | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(12,4) | Alíquota de ICMS Fecp. | OPERACIONAL | — |
| BONIFIC | VARCHAR2(1) | Indica se o item é bonificado ou não | OPERACIONAL | — |
| BASECBS | NUMBER(18,6) | Valor base para calculo do valor CBS | OPERACIONAL | — |
| BASEIBS | NUMBER(18,6) | Valor base para calculo do valor IBS | OPERACIONAL | — |
| BASEIS | NUMBER(18,6) | Valor base para calculo do valor IS | OPERACIONAL | — |
| ALIQCBS | NUMBER(18,6) | Alíquota CBS | OPERACIONAL | — |
| ALIQIBS | NUMBER(23,10) | Aliquota para calculo do valor IBS | OPERACIONAL | — |
| ALIQIS | NUMBER(18,6) | Alíquota do Imposto Seletivo | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor da CBS | OPERACIONAL | — |
| VLIBS | NUMBER(18,6) | Valor do imposto IBS | OPERACIONAL | — |
| VLIS | NUMBER(18,6) | Valor do Imposto Seletivo | OPERACIONAL | — |
| RETORNO_SERVICO_CBS | CLOB | Retorno CBS | OPERACIONAL | — |
| RETORNO_SERVICO_IBS | CLOB | Retorno IBS | OPERACIONAL | — |
| RETORNO_SERVICO_IS | CLOB | Retorno IS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
