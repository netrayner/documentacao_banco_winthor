# 📊 Tabela: PCNFBASESAID

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIALNF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| ESPECIE | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DTSAIDA | DATE | Sem descrição | OPERACIONAL | — |
| DTCANCEL | DATE | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PERCICM | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| UF | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLTOTAL | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| CODCONT | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| VLBASE | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLICMS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLISENTAS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLOUTRAS | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(150) | Sem descrição | OPERACIONAL | — |
| FLAG | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VLDESDOBRADO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| BASEST | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLST | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLBASEIPI | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLIPI | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| PERCIPI | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| DTGERA | DATE | Sem descrição | OPERACIONAL | — |
| BCIMPESTADUAL | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLIMPESTADUAL | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| TIPOFJ | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLPISRETIDO | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLREPASSE | NUMBER(12,2) | Sem descrição | OPERACIONAL | — |
| VLBASEBCR | NUMBER(18,2) | Valor Base de cálculo BCR. | OPERACIONAL | — |
| VLSTBCR | NUMBER(18,2) | Valor de BCR. | OPERACIONAL | — |
| TIPOREGISTRO | VARCHAR2(2) | Identifica o tipo do registro do livro fiscal (N - normal, D - Despesas Acessórias e F - Frete). | OPERACIONAL | — |
| VLISENTAS_DAPI | NUMBER(12,2) | Valor de isentas para DAPI no campo de observação. | OPERACIONAL | — |
| VLNAOTRIB_DAPI | NUMBER(12,2) | Valor de não tributados para DAPI no campo de observação. | OPERACIONAL | — |
| VLBASERED_DAPI | NUMBER(12,2) | Valor de redução de base de cálculo para DAPI no campo de observação. | OPERACIONAL | — |
| VLSUSPENSAS_DAPI | NUMBER(12,2) | Valor de suspensas para DAPI no campo de observação. | OPERACIONAL | — |
| VLST_DAPI | NUMBER(12,2) | Valor de substituição tributária para DAPI no campo de observação. | OPERACIONAL | — |
| VLOUTRAS_DAPI | NUMBER(12,2) | Valor de outras para DAPI no campo de observação. | OPERACIONAL | — |
| CLIENTE | VARCHAR2(60) | Indica a razão social do cliente. | OPERACIONAL | — |
| CGC | VARCHAR2(18) | Indica o CNPJ do cliente. | OPERACIONAL | — |
| IE | VARCHAR2(15) | Indica a insc. estadual do cliente | OPERACIONAL | — |
| VLISENTASIPI | NUMBER(12,2) | Indica o valor de isenção do IPI. | OPERACIONAL | — |
| VLOUTRASIPI | NUMBER(12,2) | indica o valor de outras do IPI. | OPERACIONAL | — |
| VLBASEFRETE | NUMBER(12,2) | Indica o valor base do frete na nota fiscal. | OPERACIONAL | — |
| VLBASEOUTRASDESP | NUMBER(12,2) | Indica o valor base despesas acessorias na nota fiscal. | OPERACIONAL | — |
| VLFRETE | NUMBER(12,2) | Indica o valor do frete na nota fiscal. | OPERACIONAL | — |
| VLOUTRASDESP | NUMBER(12,2) | Indica o valor despesas acessorias na nota fiscal. | OPERACIONAL | — |
| SUBSERIE | VARCHAR2(2) | Indica a subsérie da nota fiscal. | OPERACIONAL | — |
| VLBASENAOTRIB | NUMBER(12,2) | Indica o valor base não tributado. | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Indica o código da operação. | OPERACIONAL | — |
| UFFILIAL | VARCHAR2(2) | Indica a UF da filial. | OPERACIONAL | — |
| VLPIS | NUMBER(16,2) | Indica o valor do PIS. | OPERACIONAL | — |
| VLCOFINS | NUMBER(16,2) | Indica o valor do COFINS. | OPERACIONAL | — |
| VLBASE_REDUCAO | NUMBER(12,2) | Indica o valor da redução de base de ICMS. | OPERACIONAL | — |
| BASESTFORANF | NUMBER(16,2) | Indica a base do ST fora da nota fiscal. | OPERACIONAL | — |
| VLSTFORANF | NUMBER(16,2) | Indica o valor de ST fora da nota fiscal. | OPERACIONAL | — |
| VLBASEOUTRASIPI | NUMBER(16,2) | Indica o valor base não tributada do IPI para outras. | OPERACIONAL | — |
| VLBASEISENTASIPI | NUMBER(16,2) | Indica o valor base não tributada do IPI para isentas. | OPERACIONAL | — |
| VLICMSDIFERIDO | NUMBER(12,2) | Valor do ICMS Diferido | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação Tributária do registro | OPERACIONAL | — |
| PERCICMNAOTRIB | NUMBER(10,2) | Percentual do ICMS não tributado | OPERACIONAL | — |
| VLICMSNAOTRIB | NUMBER(12,2) | Valor do ICMS não tributado | OPERACIONAL | — |
| VLDESCREDUCAOPIS | NUMBER(24,6) | Valor de Desconto da Redução do PIS | OPERACIONAL | — |
| VLDESCREDUCAOCOFINS | NUMBER(24,6) | Valor de Desconto da Redução do COFINS | OPERACIONAL | — |
| VLCREDPRESUMIDO | NUMBER(20,2) | Valor do crédito presumido. | OPERACIONAL | — |
| VLFCP | NUMBER(22,2) | Valor do fundo de combate a pobreza destinado a UF de Destino | OPERACIONAL | — |
| VLICMSUFREM | NUMBER(22,2) | Valor do ICMS interestadual para a UF do Remetente | OPERACIONAL | — |
| VLICMSUFDEST | NUMBER(22,2) | Valor do ICMS Interestadual para a UF de Destino | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,2) | valor do difal | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(22,2) | valor da base da partilha para o destinatario | OPERACIONAL | — |
| VLIPIDEVFORNEC | NUMBER | Valor IPI Devolução fornecedor | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor FECP | OPERACIONAL | — |
| VLACRESCIMOFUNCEP | NUMBER(18,6) | Valor de Acréscimo do Fundo de Combate e Erradicação da Pobreza | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(8,4) | Percentual de acrescimento FCP | OPERACIONAL | — |
| VLBASEFCPICMS | NUMBER(18,6) | Base de Cálculo do FCP ICMS | OPERACIONAL | — |
| VLBASEFCPST | NUMBER(18,6) | Base de Cálculo do FCP ST | OPERACIONAL | — |
| ALIQICMSFECP | NUMBER(8,4) | Alíquota do FCP ST | OPERACIONAL | — |
| VLICMSBCR | NUMBER(18,6) | Valor ICMS de Base Cálculo de Retenção | OPERACIONAL | — |
| VLICMSBR | NUMBER(18,6) | Valor ICMS de Base Cálculo de Retenção | OPERACIONAL | — |
| VLDESCONTO | NUMBER(12,2) | Valor do Desconto conforme regra de cada tipo de nota | OPERACIONAL | — |
| VLPRODUTO | NUMBER(12,2) | Valor dos produtos conforme cada regra de tipo de nota | OPERACIONAL | — |
| NUMSQL | VARCHAR2(2) | NUMERO DO SQL | OPERACIONAL | — |
| VBASEIBSCBS | NUMBER(15,2) | Valor da base de cálculo do IBS/CBS | OPERACIONAL | — |
| VLCBS | NUMBER(15,2) | Valor do CBS | OPERACIONAL | — |
| VLIBSMUN | NUMBER(15,2) | Valor do IBS Municipal | OPERACIONAL | — |
| VLIBSUF | NUMBER(15,2) | Valor do IBS Estadual | OPERACIONAL | — |
| VBASEIS | NUMBER(15,2) | Base de cálculo do IS | OPERACIONAL | — |
| VLIS | NUMBER(15,2) | Valor do IS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
