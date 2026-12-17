# 📊 Tabela: PCORCAVENDAICESTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMORCA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODAUXILIAR | NUMBER(16,0) | Sem descrição | OPERACIONAL | — |
| CODPRODMP | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTMP | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PBASERCA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| BASEICST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| ST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| STCLIENTEGNRE | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCIPI | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCISS | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VLISS | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLDESCSUFRAMA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLCUSTOCONT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| VLDESCCUSTOCMV | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| CODST | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERDESCTAB | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| IVA | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| ALIQICMS1 | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| ALIQICMS2 | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PAUTA | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERCBASERED | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CUSTOFINEST | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDSTFONTE | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERCBASEREDST | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERDESCCUSTO | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CODICMTAB | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| TXVENDA | NUMBER(8,6) | Sem descrição | OPERACIONAL | — |
| PERFRETECMV | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| VLDIFALIQUOTAS | NUMBER(18,6) | Valor da diferença de aliquotas. | OPERACIONAL | — |
| BASEDIFALIQUOTAS | NUMBER(18,6) | Base da diferença entre alíquotas. | OPERACIONAL | — |
| PERCDIFALIQUOTAS | NUMBER(8,4) | Percentual de diferença de tributação. | OPERACIONAL | — |
| PERCOM2 | NUMBER(8,4) | Indica a comissão do primeiro profissional. | OPERACIONAL | — |
| PERCOM3 | NUMBER(8,4) | Indica a comissão do segundo profissional. | OPERACIONAL | — |
| PERCOM4 | NUMBER(8,4) | Indica a comissão do terceiro profissional. | OPERACIONAL | — |
| VLBASEPARTDEST | NUMBER(18,6) | Valor da base de calculo na Uf de destino | OPERACIONAL | — |
| ALIQFCP | NUMBER(18,6) | Aliquota de FCP (fundo de combate a pobreza) | OPERACIONAL | — |
| ALIQINTERNADEST | NUMBER(18,6) | Aliquota de ICMS interna na UF de destino | OPERACIONAL | — |
| VLFCPPART | NUMBER(18,6) | Valor do FUNCEP | OPERACIONAL | — |
| VLICMSPARTDEST | NUMBER(18,6) | Valor do ICMS Interestadual para a UF Destino | OPERACIONAL | — |
| VLICMSPART | NUMBER(18,6) | Valor de ICMS de partilha (valor que deverá ser utilizado para acrescer o valor do produto) | OPERACIONAL | — |
| PERCBASEREDPART | NUMBER(5,2) | Redução aplicada na base de Partilha no orçamento | OPERACIONAL | — |
| PERCPROVPART | NUMBER(5,2) | Percentual provisório de partilha de ICMS | OPERACIONAL | — |
| VLICMSDIFALIQPART | NUMBER(22,6) | Valor de ICMS do diferencial de aliquota da partilha de ICMS | OPERACIONAL | — |
| VLICMSPARTREM | NUMBER(18,6) | Valor do ICMS de partilha para UF remetente | OPERACIONAL | — |
| ALIQINTERORIGPART | NUMBER(18,6) | Valor de ICMS da UF de origem | OPERACIONAL | — |
| VLIPIPTABELA | NUMBER(18,6) | Valor de IPI relativo ao preço de tabela | OPERACIONAL | — |
| VLIPIPBASERCA | NUMBER(18,6) | Valor de IPI relativo ao preço base RCA | OPERACIONAL | — |
| STPTABELA | NUMBER(18,6) | Valor de ST relativo ao preço de tabela | OPERACIONAL | — |
| STPBASERCA | NUMBER(18,6) | Valor de ST relativo ao preço base RCA | OPERACIONAL | — |
| VLICMSPARTPTABELA | NUMBER(18,6) | Valor ICMS Partilha relativo ao preço de tabela | OPERACIONAL | — |
| VLICMSPARTPBASERCA | NUMBER(18,6) | Valor ICMS Partilha relativo ao preço base RCA | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Define o CFOP do item no orçamento (Cesta) | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Define o CST do item no orçamento (Cesta) | OPERACIONAL | — |
| CODPRODTINTA | VARCHAR2(40) | CÓDIGO DO PRODUTO TINTA | OPERACIONAL | — |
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
| UTILIZOUMOTORCALCULO | VARCHAR2(1) | Indica se utilizou motor de calculo para calcular o preço de venda | OPERACIONAL | — |
| ALIQCBS | NUMBER(23,10) | Aliquota para calculo do valor CBS | OPERACIONAL | — |
| ALIQIBS | NUMBER(23,10) | Aliquota para calculo do valor IBS | OPERACIONAL | — |
| ALIQIS | NUMBER(23,10) | Aliquota para calculo do valor IS | OPERACIONAL | — |
| BASECBS | NUMBER(23,10) | Valor base para calculo do valor CBS | OPERACIONAL | — |
| BASEIBS | NUMBER(23,10) | Valor base para calculo do valor IBS | OPERACIONAL | — |
| BASEIS | NUMBER(23,10) | Valor base para calculo do valor IS | OPERACIONAL | — |
| VLCBS | NUMBER(23,10) | Valor do imposto CBS | OPERACIONAL | — |
| VLIBS | NUMBER(23,10) | Valor do imposto IBS | OPERACIONAL | — |
| VLIS | NUMBER(23,10) | Valor do imposto IS | OPERACIONAL | — |
| CODCBS | NUMBER(10,0) | Código da tributação do imposto CBS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODIBS | NUMBER(10,0) | Código da tributação do imposto IBS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CODIS | NUMBER(10,0) | Código da tributação do imposto IS na tabela PCTRIBUTACAO | OPERACIONAL | — |
| CPFRESPTECNICOAGRICOLA | VARCHAR2(11) | CPF Responsável Técnico Agrícola | OPERACIONAL | — |
| NUMRECEITUARIOAGRICOLA | VARCHAR2(30) | Número Receituário Agrícola | OPERACIONAL | — |
| RETORNO_SERVICO_CBS | CLOB | Retorno CBS | OPERACIONAL | — |
| RETORNO_SERVICO_IBS | CLOB | Retorno IBS | OPERACIONAL | — |
| RETORNO_SERVICO_IS | CLOB | Retorno IS | OPERACIONAL | — |
| VLBASEIPI | NUMBER(18,6) | Valor base de IPI | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
