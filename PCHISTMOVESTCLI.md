# 📊 Tabela: PCHISTMOVESTCLI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código Filial | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Código Interno do Produto | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descrição do Produto | OPERACIONAL | — |
| EMBALAGEM | VARCHAR2(12) | Embalagem | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo da Mercadoria | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Situaçao Tributária | OPERACIONAL | — |
| NBM | VARCHAR2(15) | NBM | OPERACIONAL | — |
| UNIDADE | VARCHAR2(2) | Unidade do Produto | OPERACIONAL | — |
| DV | NUMBER(1,0) | Digito Verificador | OPERACIONAL | — |
| PERICM | NUMBER(10,2) | % do ICMS | OPERACIONAL | — |
| PERPIS | NUMBER(12,4) | % do PIS | OPERACIONAL | — |
| PERCOFINS | NUMBER(12,4) | % do COFINS | OPERACIONAL | — |
| CUSTOCONT | NUMBER(18,6) | Custo Contábíl | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente | OPERACIONAL | — |
| DTMOV | DATE | Data da movimentação | OPERACIONAL | — |
| CODOPER | VARCHAR2(1) | Codigo do operação | OPERACIONAL | — |
| QT | NUMBER(18,6) | Quantidade | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Numero da nota | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Numero de transação de entrada | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numero de transação de venda | OPERACIONAL | — |
| DTMOVLOG | DATE | Data de movimentação de log | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Custo Financeiro | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Custo Real | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Custo rep | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | Custo da Última Entrada | OPERACIONAL | — |
| VALORULTENT | NUMBER(18,6) | Valor da Última Entrada | OPERACIONAL | — |
| TIPOMERCDEPTO | VARCHAR2(2) | Tipo mercadoria departamento | OPERACIONAL | — |
| CODGENEROFISCAL | NUMBER(6,0) | Codigo genero fiscal | OPERACIONAL | — |
| PISCOFINSRETIDO | VARCHAR2(1) | Pis cofins retido | OPERACIONAL | — |
| CUSTODOLAR | NUMBER(18,6) | Custo Dolar | OPERACIONAL | — |
| CUSTOREALSEMST | NUMBER(18,6) | Custo real sem st | OPERACIONAL | — |
| DTGERACAO | DATE | Data da geração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
