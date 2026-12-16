# 📊 Tabela: PCMOVESTCLIPREFAT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código Cliente | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código Filial | OPERACIONAL | — |
| CODGENEROFISCAL | NUMBER(6,0) | Código genero fiscal | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Código Interno do Produto | OPERACIONAL | — |
| CODOPER | VARCHAR2(1) | Código da operação | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código Produto | OPERACIONAL | — |
| CUSTOCONT | NUMBER(18,6) | Custo Contábíl | OPERACIONAL | — |
| CUSTODOLAR | NUMBER(18,6) | Custo do dólar | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Custo financeiro | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Custo Real | OPERACIONAL | — |
| CUSTOREALSEMST | NUMBER(18,6) | Custo real sem o ST | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo de reposição | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | Custo da Última Entrada | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descrição do Produto | OPERACIONAL | — |
| DTMOV | DATE | Data Movimentação | OPERACIONAL | — |
| DTMOVLOG | DATE | Data movimento Log | OPERACIONAL | — |
| DV | NUMBER(1,0) | Digito Verificador | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Embalagem | OPERACIONAL | — |
| NBM | VARCHAR2(15) | Informação NBM | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número Transação de Entrada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número Transação de Saída | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | % do COFINS | OPERACIONAL | — |
| PERICM | NUMBER(10,2) | % do ICMS | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | % do PIS | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Informa se o PIS e COFINS foi retido | OPERACIONAL | — |
| QT | NUMBER(18,6) | Quantidade | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situaçao Tributária | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo da Mercadoria | OPERACIONAL | — |
| TIPOMERCDEPTO | VARCHAR2(2) | Tipo mercadoria por departamento | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Unidade do Produto | OPERACIONAL | — |
| VALORULTENT | NUMBER(18,6) | Valor da Última Entrada | OPERACIONAL | — |
| DATACONSOLIDACAOPREFAT | DATE | Data Consolidação Pré Faturamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
