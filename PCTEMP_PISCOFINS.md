# 📊 Tabela: PCTEMP_PISCOFINS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPOMOV | CHAR(1) | Tipo Movimentação | OPERACIONAL | — |
| NAT_BC_CRED | VARCHAR2(2) | Natureza Base do Crédito | OPERACIONAL | — |
| CODPROD | VARCHAR2(60) | Código Produto | OPERACIONAL | — |
| CST_PIS | NUMBER(3,0) | Código Situação Tributária PIS | OPERACIONAL | — |
| CST_COFINS | NUMBER(3,0) | Código Situação Tributária COFINS | OPERACIONAL | — |
| VLOPER | NUMBER(18,2) | Valor Operação | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(18,2) | Valor Base PIS/COFINS | OPERACIONAL | — |
| PERPIS | NUMBER(10,4) | Percentual PIS | OPERACIONAL | — |
| VLPIS | NUMBER(18,2) | Valor PIS | OPERACIONAL | — |
| PERCOFINS | NUMBER(10,4) | Percentual COFINS | OPERACIONAL | — |
| VLCOFINS | NUMBER(18,2) | Valor CO}FINS | OPERACIONAL | — |
| REGISTRO | VARCHAR2(4) | Registro | OPERACIONAL | — |
| MODELO | VARCHAR2(2) | Modelo | OPERACIONAL | — |
| CODCONT | NUMBER(2,0) | Código Contábil | OPERACIONAL | — |
| CODFISCAL | NUMBER(4,0) | Código Fiscal | OPERACIONAL | — |
| CODCRED | NUMBER(3,0) | Código Crédito | OPERACIONAL | — |
| NCM | VARCHAR2(15) | NCM | OPERACIONAL | — |
| NAT_REC | NUMBER(10,0) | Natureza Recolhimento | OPERACIONAL | — |
| IDREG | NUMBER(2,0) | ID Registro | OPERACIONAL | — |
| BASE_QUANT_PIS | NUMBER(18,3) | Base Quantidade PIS | OPERACIONAL | — |
| PERPIS_REAIS | NUMBER(18,4) | Percentual PIS Reais | OPERACIONAL | — |
| BASE_QUANT_COFINS | NUMBER(18,3) | Base Quantidade COFINS | OPERACIONAL | — |
| PERCOFINS_REAIS | NUMBER(18,4) | Percentual COFINS Reais | OPERACIONAL | — |
| COD_CTA | VARCHAR2(60) | Código Conta | OPERACIONAL | — |
| DESC_COMPL | VARCHAR2(200) | Descrição Complementar | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Sem descrição | OPERACIONAL | — |
| CODCONTACONTSPED | VARCHAR2(255) | Código de Contas Contábeis para geração do SPED | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir Valor do ICMS na Base de Cálculo do PIS/COFINS | OPERACIONAL | — |
| VLICMS | NUMBER(22,6) | Valor do ICMS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
