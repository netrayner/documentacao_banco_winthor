# 📊 Tabela: PCCOTAI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPESQUISA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODCONCOR | VARCHAR2(4) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PUNIT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| DATALANC | DATE | Sem descrição | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CUSTOFIN | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| CUSTOREAL | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| CUSTOULTENT | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PVENDAEMBALAGEM | NUMBER(18,6) | Preço de venda atual da embalagem do produto. | OPERACIONAL | — |
| PVENDAPRODUTO | NUMBER(18,6) | Preço de venda atual do produto. | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Código auxiliar da embalagem que foi cotada. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial que foi realizado a cotação. | OPERACIONAL | — |
| PUNITATAC | NUMBER(18,6) | Preço de atacado na cotação | OPERACIONAL | — |
| PVENDAATACADO | NUMBER(18,6) | Valor para gravar o preço de venda do atacado | OPERACIONAL | — |
| OBSDECISAO | VARCHAR2(100) | Observação sobre tomada de decisão. | OPERACIONAL | — |
| PDECISAO | NUMBER(18,6) | Preço de tomada de decisão. | OPERACIONAL | — |
| EMOFERTA | VARCHAR2(1) | Em Oferta | OPERACIONAL | — |
| GATILHOATACADO | VARCHAR2(50) | Gatilho Atacado | OPERACIONAL | — |
| VALORGATILHO | NUMBER(18,6) | Valor Gatilho | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
