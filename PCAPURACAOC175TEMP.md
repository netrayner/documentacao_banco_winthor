# 📊 Tabela: PCAPURACAOC175TEMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPO | VARCHAR2(2) | Tabela para armazenar as informações do registro C175 | OPERACIONAL | — |
| QTCONT_LITRAGEM | NUMBER(22,6) | Definir se e entrada ou saida E/S | OPERACIONAL | — |
| QTLITRAGEM | NUMBER(22,6) | Quantidade Litragem | OPERACIONAL | — |
| CFOP | NUMBER(8,0) | Fator de conversao litragem | OPERACIONAL | — |
| VL_OPR | NUMBER(22,6) | Codigo Fiscal | OPERACIONAL | — |
| VL_DESC | NUMBER(22,6) | Valor da operacao | OPERACIONAL | — |
| CST_PIS | NUMBER(3,0) | Valor do desconto | OPERACIONAL | — |
| VL_BC_PIS | NUMBER(22,6) | Situacao Tributária do PIS | OPERACIONAL | — |
| ALIQ_PIS | NUMBER(10,4) | Valor da Base de Cálculo do PIS | OPERACIONAL | — |
| VL_PIS | NUMBER(22,6) | Alíquota do PIS | OPERACIONAL | — |
| CST_COFINS | NUMBER(3,0) | Valor do PIS | OPERACIONAL | — |
| VL_BC_COFINS | NUMBER(22,6) | Situacao Tributária do COFINS | OPERACIONAL | — |
| ALIQ_COFINS | NUMBER(10,4) | Valor da Base de Cálculo do COFINS | OPERACIONAL | — |
| VL_COFINS | NUMBER(22,6) | Alíquota do COFINS | OPERACIONAL | — |
| COD_CTA | VARCHAR2(60) | Valor do COFINS | OPERACIONAL | — |
| INFO_COMPL | VARCHAR2(100) | Código da conta | OPERACIONAL | — |
| NCM | VARCHAR2(15) | Informações complementares | OPERACIONAL | — |
| CODPROD | VARCHAR2(60) | Nomeclatura comum do Mercosul | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Codigo do Produto | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Numero da transacao de venda | OPERACIONAL | — |
| NAT_REC_PIS | NUMBER(10,0) | Natureza da base de calculo de pis | OPERACIONAL | — |
| NAT_REC_COFINS | NUMBER(10,0) | Natureza da base de calculo de cofins | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODCONTACONTSPED | VARCHAR2(255) | Código de Contas Contábeis para geração do SPED | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir Valor do ICMS na Base de Cálculo do PIS/COFINS | OPERACIONAL | — |
| VLICMS | NUMBER(22,6) | Valor do ICMS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
