# 📊 Tabela: PCDADOSECF_TEMP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CAIXA | NUMBER(4,0) | Caixa | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | Número Caixa Fiscal | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(50) | Número Série Equipamento | OPERACIONAL | — |
| SITUACAO | VARCHAR2(2) | Situação | OPERACIONAL | — |
| ESPECIE | VARCHAR2(3) | Espécie | OPERACIONAL | — |
| DTSAIDA | DATE | Data Saída | OPERACIONAL | — |
| DTCANCEL | DATE | Data Cancelada | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número Nota | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número Transação Venda | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código Filial | OPERACIONAL | — |
| VLTOTAL | NUMBER(12,2) | Valor Total | OPERACIONAL | — |
| CODPROD | NUMBER(10,0) | Código Produto | OPERACIONAL | — |
| UNIDADE | VARCHAR2(10) | Unidade | OPERACIONAL | — |
| DESCUNIDADE | VARCHAR2(60) | Descrição Unidade | OPERACIONAL | — |
| NBM | VARCHAR2(30) | NCM | OPERACIONAL | — |
| QTUNITCX | NUMBER(8,2) | Quantidade Unitário Caixa | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(30) | Embalagem | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(100) | Descrição | OPERACIONAL | — |
| CODFISCAL | NUMBER(4,0) | Código Fiscal | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situação Tributária | OPERACIONAL | — |
| CST_PIS | NUMBER(3,0) | Código Situação Tributária PIS | OPERACIONAL | — |
| CODECF | VARCHAR2(10) | Código ECF | OPERACIONAL | — |
| CODTOT | VARCHAR2(10) | Código Total | OPERACIONAL | — |
| QTCONT | NUMBER(20,6) | Quantidade Contábil | OPERACIONAL | — |
| PUNITCONT | NUMBER(20,6) | Valor unitário contábil | OPERACIONAL | — |
| VLITEM | NUMBER(20,2) | Valor Item | OPERACIONAL | — |
| VLITEM_BRUTO | NUMBER(20,2) | Valor Bruto Item | OPERACIONAL | — |
| VLDESCONTO | NUMBER(20,2) | Valor Desconto | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(20,2) | valor base PIS/COFINS | OPERACIONAL | — |
| PERPIS | NUMBER(10,4) | Percentual PIS | OPERACIONAL | — |
| VLPIS | NUMBER(20,2) | Valor PIS | OPERACIONAL | — |
| PERCOFINS | NUMBER(10,4) | Percentual COFINS | OPERACIONAL | — |
| VLCOFINS | NUMBER(20,2) | Valor COFINS | OPERACIONAL | — |
| VLBASE | NUMBER(20,2) | Valor Base | OPERACIONAL | — |
| PERCICM | NUMBER(10,2) | Percentual ICMS | OPERACIONAL | — |
| VLICMS | NUMBER(20,2) | Valor ICMS | OPERACIONAL | — |
| QTLITRAGEM | NUMBER(18,6) | Quantidade Litragem | OPERACIONAL | — |
| VLPIS_UNITARIO | NUMBER(18,6) | Valor Unitário PIS | OPERACIONAL | — |
| VLCOFINS_UNITARIO | NUMBER(18,6) | Valor Unitário COFINS | OPERACIONAL | — |
| CGC | VARCHAR2(18) | CNPJ | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Importado | OPERACIONAL | — |
| PARTICIPANTE | VARCHAR2(100) | Participante | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | Consumidor final | OPERACIONAL | — |
| CODPART | NUMBER(6,0) | Código Perticipante | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(1) | Origem Mercadoria Tributada | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Código Interno | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código do CEST | OPERACIONAL | — |
| PRODDESCRICAOCONTRATO | VARCHAR2(300) | Produto descrição de contrato | OPERACIONAL | — |
| CODCONTACONTSPED | VARCHAR2(255) | Código de Contas Contábeis para geração do SPED | OPERACIONAL | — |
| DEDUZIRICMSBASEPISCOFINS | VARCHAR2(1) | Deduzir Valor do ICMS na Base de Cálculo do PIS/COFINS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
