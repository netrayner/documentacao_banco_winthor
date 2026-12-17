# 📊 Tabela: PCCOTAFV

> **Descrição (Oracle):** Tabela com cotações feitas no palm

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(8,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Sequencial do produto | CHAVE PRIMÁRIA (PK) | — |
| CODCONC | VARCHAR2(40) | Codigo do Concorrente | CHAVE PRIMÁRIA (PK) | — |
| CGCCLI | VARCHAR2(18) | CGC do cliente | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(8,0) | Codigo do rca | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(8,0) | Codigo do cliente | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(300) | Mensagem de retorno da package | OPERACIONAL | — |
| IMPORTADO | NUMBER(1,0) | Flag de controle de importação | OPERACIONAL | — |
| PUNIT | NUMBER(18,6) | Preço cotado | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Numero da regiao | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da Filial | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Preço de tabela do produto cotado | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Codigo do plano de pagamento | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Custo Financeiro | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Custo Real | OPERACIONAL | — |
| PRAZO | NUMBER(4,0) | Prazo | OPERACIONAL | — |
| DATADOC | DATE | Data Documento | OPERACIONAL | — |
| PRECOCON1 | NUMBER(10,2) | Preço concorrente 1 | OPERACIONAL | — |
| PRECOCON2 | NUMBER(10,2) | Preço concorrente 2 | OPERACIONAL | — |
| PRECOCON3 | NUMBER(10,2) | Preço concorrente 3 | OPERACIONAL | — |
| PRECOCON4 | NUMBER(10,2) | Preço concorrente 4 | OPERACIONAL | — |
| PRECOCON5 | NUMBER(10,2) | Preço concorrente 5 | OPERACIONAL | — |
| OBS | VARCHAR2(30) | observação | OPERACIONAL | — |
| OBS2 | VARCHAR2(500) | Observação 2 | OPERACIONAL | — |
| ESTOQUE | VARCHAR2(1) | Flag de indicação de estoque | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Codigo Auxiliar | OPERACIONAL | — |
| LISTA | NUMBER(6,0) | Lista | OPERACIONAL | — |
| PERCMAXDESCMERCADO | NUMBER(7,4) | Percentual Maximo de desconto do Mercado | OPERACIONAL | — |
| CODPRODCONC | NUMBER(6,0) | Codigo do produto no concorrente | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão da Cotação | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração da Cotação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
