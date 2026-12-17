# 📊 Tabela: PCCOTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOTACAO | NUMBER(8,0) | Código cotação | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(8,0) | Produto | OPERACIONAL | — |
| CODCONC | VARCHAR2(4) | Concorrente | OPERACIONAL | — |
| CODCLI | NUMBER(8,0) | Cliente | OPERACIONAL | — |
| PUNIT | NUMBER(18,6) | Vlr unitário | OPERACIONAL | — |
| DATA | DATE | Data | OPERACIONAL | — |
| CODUSUR | NUMBER(8,0) | RCA | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Nº região | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Preço tabela | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Plano de pagamento | OPERACIONAL | — |
| FONTE | VARCHAR2(1) | Fonte | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Custo financeiro | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Custo real | OPERACIONAL | — |
| PRAZO | NUMBER(4,0) | Prazo | OPERACIONAL | — |
| DATADOC | DATE | Data documento | OPERACIONAL | — |
| PRECOCON1 | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PRECOCON2 | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PRECOCON3 | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PRECOCON4 | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PRECOCON5 | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(30) | Observação | OPERACIONAL | — |
| ESTOQUE | VARCHAR2(1) | Estoque | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Sem descrição | OPERACIONAL | — |
| LISTA | NUMBER(6,0) | Lista | OPERACIONAL | — |
| PERCMAXDESCMERCADO | NUMBER(7,4) | Percentual máximo desconto mercado | OPERACIONAL | — |
| OBS2 | VARCHAR2(500) | OBSEVAÇÃO 2. | OPERACIONAL | — |
| CODPRODCONC | NUMBER(6,0) | Gravar o produto concorrente | OPERACIONAL | — |
| PUNITATAC | NUMBER(18,6) | Preço de atacado na cotação | OPERACIONAL | — |
| NUMPESQUISA | NUMBER(10,0) | Número da pesquisa | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Tipo da embalagem do item. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
