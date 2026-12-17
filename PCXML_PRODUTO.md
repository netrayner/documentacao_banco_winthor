# 📊 Tabela: PCXML_PRODUTO

> **Descrição (Oracle):** Tabela responsável por armazenar os itens do xml para comparação

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(9,0) | Código do produto no winthor | OPERACIONAL | — |
| PROD_NUMNOTA | NUMBER(9,0) | Número da nota fiscal do xml | OPERACIONAL | — |
| PROD_NITEM | NUMBER(4,0) | Número do item no xml | OPERACIONAL | — |
| PROD_CPROD | VARCHAR2(60) | Valor da TAG cprod no xml | OPERACIONAL | — |
| PROD_CEAN | VARCHAR2(20) | Código de barras do xml | OPERACIONAL | — |
| PROD_XPROD | VARCHAR2(200) | Descrição do produto | OPERACIONAL | — |
| PROD_NCM | VARCHAR2(10) | Ncm do produto no xml | OPERACIONAL | — |
| PROD_CEST | VARCHAR2(10) | Código CEST | OPERACIONAL | — |
| PROD_INDESCALA | VARCHAR2(1) | Indicador de escala | OPERACIONAL | — |
| PROD_CFOP | VARCHAR2(4) | Código Fiscal de Operações e Prestações | OPERACIONAL | — |
| PROD_UCOM | VARCHAR2(6) | Unidade comercial | OPERACIONAL | — |
| PROD_QCOM | NUMBER(18,4) | Quantidade comercial | OPERACIONAL | — |
| PROD_VUNCOM | NUMBER(22,10) | Valor unitário comercial | OPERACIONAL | — |
| PROD_VPROD | NUMBER(18,2) | Valor do produto | OPERACIONAL | — |
| PROD_CEANTRIB | VARCHAR2(15) | CEAN tributário | OPERACIONAL | — |
| PROD_UTRIB | VARCHAR2(6) | Unidade tributária | OPERACIONAL | — |
| PROD_QTRIB | NUMBER(18,4) | Quantidade tributária | OPERACIONAL | — |
| PROD_VUNTRIB | NUMBER(22,10) | Valor unitário tributário | OPERACIONAL | — |
| PROD_INDTOT | VARCHAR2(1) | Indicador de totalização | OPERACIONAL | — |
| PROD_XPED | VARCHAR2(15) | Descrição do pedido | OPERACIONAL | — |
| PROD_NITEMPED | NUMBER(6,0) | Número do item no pedido de compra | OPERACIONAL | — |
| RASTRO_NLOTE | VARCHAR2(40) | Identificador do numero do lote | OPERACIONAL | — |
| RASTRO_QLOTE | NUMBER(22,12) | Quantidade do lote | OPERACIONAL | — |
| RASTRO_DFAB | DATE | Data de fabricação | OPERACIONAL | — |
| RASTRO_DVAL | DATE | Data de validade | OPERACIONAL | — |
| ATUALIZADO | VARCHAR2(1) | Flag para verificar se o registro foi atualizado pelo usuário | OPERACIONAL | — |
| PROD_CHAVENFE | VARCHAR2(44) | Chave NFE ao qual o produto se refere | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
