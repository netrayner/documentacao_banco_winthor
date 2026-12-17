# 📊 Tabela: PCITENS_PISCOFINS_TEMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMNOTA | NUMBER(10,0) | Número Nota | OPERACIONAL | — |
| DATA | DATE | Data | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Código Produto | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(200) | Descrição Produto | OPERACIONAL | — |
| CGC | VARCHAR2(18) | CNPJ | OPERACIONAL | — |
| UNIDADE | VARCHAR2(5) | Unidade | OPERACIONAL | — |
| NBM | VARCHAR2(15) | NCM | OPERACIONAL | — |
| EXTIPI | VARCHAR2(3) | Extinção TIPI | OPERACIONAL | — |
| CODFISCAL | NUMBER(4,0) | Código Fiscal | OPERACIONAL | — |
| VLITEM | NUMBER(22,2) | Valor Item | OPERACIONAL | — |
| VLDESCONTO | NUMBER(22,2) | Valor Desconto | OPERACIONAL | — |
| CODSITTRIBPISCOFINS | NUMBER(3,0) | Código Situação Tributária PIS/COFINS | OPERACIONAL | — |
| QTCONT_LITRAGEM | NUMBER(22,3) | Quantidade Litragem | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(22,2) | Valor Base PIS/COFINS | OPERACIONAL | — |
| PERPIS | NUMBER(20,4) | Percentual PIS | OPERACIONAL | — |
| PERCOFINS | NUMBER(20,4) | Percentual COFINS | OPERACIONAL | — |
| VLPIS | NUMBER(22,4) | Valor PIS | OPERACIONAL | — |
| VLCOFINS | NUMBER(22,4) | Valor COFINS | OPERACIONAL | — |
| VLPIS_UNITARIO | NUMBER(22,2) | Valor unitário PIS | OPERACIONAL | — |
| VLCOFINS_UNITARIO | NUMBER(22,2) | Valor unitário COFINS | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Código Interno | OPERACIONAL | — |
| MODELO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código do CEST | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Código de Operação | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código Filial | OPERACIONAL | — |
| CODCONTACONTSPED | VARCHAR2(255) | Código de Contas Contábeis para geração do SPED | OPERACIONAL | — |
| VLICMS | NUMBER(22,6) | Valor do ICMS | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir Valor do ICMS na Base de Cálculo do PIS/COFINS | OPERACIONAL | — |
| VLDESCICMISENCAO | NUMBER(18,6) | Valor do desconto do ICMS de isenção | OPERACIONAL | — |
| VLICMSDESONERACAO | NUMBER(18,6) | Valor do ICMS de desoneração | OPERACIONAL | — |
| VLCONTABIL | NUMBER(18,6) | Valor contábil do produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
