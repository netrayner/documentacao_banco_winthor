# 📊 Tabela: PCNFBASEENT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIALNF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DTENTRADA | DATE | Sem descrição | OPERACIONAL | — |
| DTEMISSAO | DATE | Sem descrição | OPERACIONAL | — |
| ESPECIE | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| UF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLTOTAL | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODCONT | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| VLBASE | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLICMS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLISENTAS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLOUTRAS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(500) | Observação | OPERACIONAL | — |
| FLAG | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCICM | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| VLDESDOBRADO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| BASEST | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLST | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| ALIQUOTA | NUMBER(4,2) | Sem descrição | OPERACIONAL | — |
| VLBASEIPI | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLIPI | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| PERCIPI | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| ALIQDIF | NUMBER(4,2) | Sem descrição | OPERACIONAL | — |
| DTGERA | DATE | Sem descrição | OPERACIONAL | — |
| TIPOCOMPRA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| BCIMPESTADUAL | NUMBER(12,2) | Armazena o valor de ajuste da Base de Calc. do ICMS Retido especifico no caso de UF = PI/MA. | OPERACIONAL | — |
| VLIMPESTADUAL | NUMBER(12,2) | Armazena o valor de ajuste do ICMS Retido especifico no caso de UF = PI/MA. | OPERACIONAL | — |
| BASESTFORANF | NUMBER(12,2) | Base de cálculo Substituição Tributária fora da nota. | OPERACIONAL | — |
| VLSTFORANF | NUMBER(12,2) | Valor da Substituição Tributária fora da nota. | OPERACIONAL | — |
| TIPOREGISTRO | VARCHAR2(2) | Identifica o tipo do registro do livro fiscal (N - normal, D - Despesas Acessórias e F - Frete). | OPERACIONAL | — |
| VLISENTAS_DAPI | NUMBER(12,2) | Valor de isentas para DAPI no campo de observação. | OPERACIONAL | — |
| VLNAOTRIB_DAPI | NUMBER(12,2) | Valor de não tributados para DAPI no campo de observação. | OPERACIONAL | — |
| VLBASERED_DAPI | NUMBER(12,2) | Valor de redução de base de cálculo para DAPI no campo de observação. | OPERACIONAL | — |
| VLSUSPENSAS_DAPI | NUMBER(12,2) | Valor de suspensas para DAPI no campo de observação. | OPERACIONAL | — |
| VLST_DAPI | NUMBER(12,2) | Valor de substituição tributária para DAPI no campo de observação. | OPERACIONAL | — |
| VLOUTRAS_DAPI | NUMBER(12,2) | Valor de outras para DAPI no campo de observação. | OPERACIONAL | — |
| FORNECEDOR | VARCHAR2(60) | Indica a razão social do fornecedor. | OPERACIONAL | — |
| CGC | VARCHAR2(18) | Indica o CNPJ do cliente. | OPERACIONAL | — |
| IE | VARCHAR2(15) | Indica a insc. estadual do cliente | OPERACIONAL | — |
| VLISENTASIPI | NUMBER(12,2) | Indica o valor de isenção do IPI. | OPERACIONAL | — |
| VLOUTRASIPI | NUMBER(12,2) | indica o valor de outras do IPI. | OPERACIONAL | — |
| VLBASEFRETE | NUMBER(12,2) | Indica o valor Base do frete na nota fiscal. | OPERACIONAL | — |
| VLBASEOUTRASDESP | NUMBER(12,2) | Indica o valor base despesas acessorias na nota fiscal. | OPERACIONAL | — |
| VLFRETE | NUMBER(12,2) | Indica o valor frete na nota fiscal. | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(12,2) | Indica o valor despesas acessorias na nota fiscal. | OPERACIONAL | — |
| VLBASENAOTRIB | NUMBER(12,2) | Indica o valor base não tributado. | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Indica o código da operação. | OPERACIONAL | — |
| UFFILIAL | VARCHAR2(2) | Indica a UF da filial. | OPERACIONAL | — |
| VLPIS | NUMBER(16,2) | Indica o valor do PIS. | OPERACIONAL | — |
| VLCOFINS | NUMBER(16,2) | Indica o valor do COFINS. | OPERACIONAL | — |
| VLBASE_REDUCAO | NUMBER(12,2) | Indica o valor da redução de base de ICMS. | OPERACIONAL | — |
| VLBASEOUTRASIPI | NUMBER(16,2) | Indica o valor base não tributada do IPI para outras. | OPERACIONAL | — |
| VLBASEISENTASIPI | NUMBER(16,2) | Indica o valor base não tributada do IPI para isentas. | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação Tributária do registro | OPERACIONAL | — |
| PERCICMNAOTRIB | NUMBER(10,2) | Percentual do ICMS não tributado | OPERACIONAL | — |
| VLICMSNAOTRIB | NUMBER(12,2) | Valor do ICMS não tributado | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(20,2) | Valor do crédito presumido. | OPERACIONAL | — |
| VLSISCOMEX | NUMBER(18,6) | Valor referente a despesas com SISCOMEX | OPERACIONAL | — |
| VLIMPORTACAO | NUMBER(18,6) | Valor do Imposto de Importação | OPERACIONAL | — |
| VLCAPATAZIA | NUMBER(18,6) | Valor da capatazia rateado entre os itens de importação | OPERACIONAL | — |
| VLAFRMM | NUMBER(18,6) | Valor do Adicional de Frete para a Renovação da Marinha Mercante | OPERACIONAL | — |
| VLSEGURO | NUMBER(18,6) | Indica o valor do seguro | OPERACIONAL | — |
| VLADUANEIRA | NUMBER(18,6) | Valor Despesa Aduaneira | OPERACIONAL | — |
| VLOUTRASDESPIMP | NUMBER(18,6) | Valor Outras Despesas Importação | OPERACIONAL | — |
| VLANTIDUMPING | NUMBER(18,6) | Valor Antidumping | OPERACIONAL | — |
| VLPISCALCDI | NUMBER(16,2) | Valor Pis para cálculo do Documento de Importação | OPERACIONAL | — |
| VLCOFINSCALCDI | NUMBER(16,2) | Valor Cofins para cálculo do Documento de Importação | OPERACIONAL | — |
| VLFRETECONT | NUMBER(16,2) | Valor do Frete para contabilidade | OPERACIONAL | — |
| VLFCP | NUMBER(22,2) | Valor do fundo de combate a pobreza destinado a UF de Destino | OPERACIONAL | — |
| VLICMSUFREM | NUMBER(22,2) | Valor do ICMS interestadual para a UF do Remetente | OPERACIONAL | — |
| VLICMSUFDEST | NUMBER(22,2) | Valor do ICMS Interestadual para a UF de Destino | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,2) | valor do difal | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(22,2) | valor da base da partilha para o destinatario | OPERACIONAL | — |
| VLDIFALIQUOTA | NUMBER(16,2) | Vl.total do diferêncial de alíquota | OPERACIONAL | — |
| VLCREDITO_CIAP | NUMBER(16,2) | Vl.total do crédito CIAP | OPERACIONAL | — |
| PERCIMPPRODUTORRURAL | NUMBER(16,2) | Vl.total do FUNRURAL | OPERACIONAL | — |
| VLOUTROSCUSTOSCUSTO | NUMBER(22,2) | valor de outros custos | OPERACIONAL | — |
| VLICMSANTECIPADO | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLIMPPRODUTORURAL | NUMBER(18,6) | Valor imposto Produtor Rural | OPERACIONAL | — |
| VLOUTROSCUSTOS | NUMBER(18,6) | Valor de outros custos do item de importação. | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor FECP | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(18,6) | Valor de Acréscimo do Fundo de Combate e Erradicação da Pobreza | OPERACIONAL | — |
| VLDESPFORANF | NUMBER(18,6) | Valor Despesa fora da nota fiscal | OPERACIONAL | — |
| VLFRETECONHEC | NUMBER(18,6) | Valor do Frete do Conhecimento | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(8,4) | Percentual de acrescimento FCP | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Base de Cálculo do FCP ICMS | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Base de Cálculo do FCP ST | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(8,4) | Alíquota do FCP ST | OPERACIONAL | — |
| PERCREDBASEPISCOFINSFRETE | NUMBER(12,4) | Percentual de redução da base para o calculo pis/cofins Frete | OPERACIONAL | — |
| VLICMSBCR | NUMBER(18,6) | Valor ICMS de Base Cálculo de Retenção | OPERACIONAL | — |
| VLSTBCR | NUMBER(18,6) | Valor ST de Base Cálculo de Retenção | OPERACIONAL | — |
| VLICMSBR | NUMBER(18,6) | Valor ICMS de Base Cálculo de Retenção | OPERACIONAL | — |
| VLFECPSTGUIA | NUMBER(18,4) | Valor do fcp st Guia | OPERACIONAL | — |
| VLSUFRAMA | NUMBER(18,6) | Valor total do Suframa | OPERACIONAL | — |
| VLBASESUFRAMA | NUMBER(18,6) | VLR DA BASE DO SUFRAMA | OPERACIONAL | — |
| NUMSQL | VARCHAR2(2) | NUMERO DO SQL | OPERACIONAL | — |
| VLPRODUTO | NUMBER(18,6) | VLR DO PRODUTO | OPERACIONAL | — |
| VLDESCONTO | NUMBER(18,6) | VALOR DO DESCONTO | OPERACIONAL | — |
| VBASEIBSCBS | NUMBER(15,2) | Valor da base de cálculo do IBS/CBS | OPERACIONAL | — |
| VLCBS | NUMBER(15,2) | Valor do CBS | OPERACIONAL | — |
| VLIBSMUN | NUMBER(15,2) | Valor do IBS Municipal | OPERACIONAL | — |
| VLIBSUF | NUMBER(15,2) | Valor do IBS Estadual | OPERACIONAL | — |
| VBASEIS | NUMBER(15,2) | Base de cálculo do IS | OPERACIONAL | — |
| VLIS | NUMBER(15,2) | Valor do IS | OPERACIONAL | — |
| VLTOTALIBS | NUMBER(15,2) | Valor total de IBS | OPERACIONAL | — |
| VICMSMONORET | NUMBER(18,6) | Valor do icms monofásico retido | OPERACIONAL | — |
| CUSTOULTENTCONT | NUMBER(18,2) | Custo última entrada contábil | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
