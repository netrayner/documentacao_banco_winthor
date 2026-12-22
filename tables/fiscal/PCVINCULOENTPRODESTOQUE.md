# 📊 Tabela: PCVINCULOENTPRODESTOQUE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSEQVINCULO | NUMBER(18,0) | Sequência de cadastro | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial da Operação | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número da transaçaõ da nota de entrada | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota de entrada | OPERACIONAL | — |
| DTINVENTARIO | DATE | Data do inventário processado | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor | OPERACIONAL | — |
| DESCRICAO_FORNECEDOR | VARCHAR2(60) | Descrição do fornecedor | OPERACIONAL | — |
| UFFORNECEDOR | VARCHAR2(2) | UF do Fornecedor | OPERACIONAL | — |
| DTENTRADA | DATE | Data da entrada | OPERACIONAL | — |
| CFOP | NUMBER(4,0) | Cfop | OPERACIONAL | — |
| CSTICMS | NUMBER(3,0) | CST | OPERACIONAL | — |
| QT | NUMBER(22,8) | Quantidade utilizada da nota de entrada | OPERACIONAL | — |
| VLBASEICMS | NUMBER(18,6) | Valor da base de icms | OPERACIONAL | — |
| VLICMS | NUMBER(18,6) | Valor do icms | OPERACIONAL | — |
| VLBASEST | NUMBER(18,6) | Valor da base do icms ST | OPERACIONAL | — |
| VLST | NUMBER(18,6) | Valor do icms ST | OPERACIONAL | — |
| VLBASEICMSBCR | NUMBER(18,6) | Valor da base do icms BCR | OPERACIONAL | — |
| VLICMSBCR | NUMBER(18,6) | Valor do icms BCR | OPERACIONAL | — |
| VLBASESTFORANF | NUMBER(18,6) | Valor da base ST fora NF | OPERACIONAL | — |
| VLSTFORANF | NUMBER(18,6) | Valor da ST fora NF | OPERACIONAL | — |
| VLBASESTBCR | NUMBER(18,6) | Valor da base ST BCR | OPERACIONAL | — |
| VLSTSTBCR | NUMBER(18,6) | Valor da ST BCR | OPERACIONAL | — |
| VLBASEPISCOFINS | NUMBER(20,6) | Valor da base de cálculo do Pis/Cofins | OPERACIONAL | — |
| VLPIS | NUMBER(18,6) | Valor do Pis | OPERACIONAL | — |
| VLCOFINS | NUMBER(24,6) | Valor do Cofins | OPERACIONAL | — |
| VLBASEIPI | NUMBER(18,6) | Valor da base de cálculo do IPI | OPERACIONAL | — |
| VLIPI | NUMBER(18,6) | Valor do IPI | OPERACIONAL | — |
| VLFECP | NUMBER(18,6) | Valor do FECP | OPERACIONAL | — |
| VLFECPSTGUIA | NUMBER(18,6) | Valor do FECP de ST Guia | OPERACIONAL | — |
| VLFCPSTRET | NUMBER(18,6) | Valor do FECP ST Retido | OPERACIONAL | — |
| PUNITCONT | NUMBER(18,6) | Valor unitário do item de entrada | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(1) | Origem da Mercadoria | OPERACIONAL | — |
| CST_H020 | VARCHAR2(3) | Cst informado na tela 1074 | OPERACIONAL | — |
| VLICMSRESTITUIR | NUMBER(18,6) | Valor ICMS a restituir (Base ST pela Alíquota interna do cadastro de produto por filial) | OPERACIONAL | — |
| CODCEST | VARCHAR2(7) | Código do CEST | OPERACIONAL | — |
| ALIQINTERNA | NUMBER(18,6) | Alíquota interna do produto | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(44) | Número da chave nfe | OPERACIONAL | — |
| NUMSEQENT | NUMBER(5,0) | Número de sequencia do item na entrada | OPERACIONAL | — |
| PERCREDBC | NUMBER(18,6) | Percentual de redução da base de ST | OPERACIONAL | — |
| PERCMVA | NUMBER(12,4) | Percentual de MVA do produto | OPERACIONAL | — |
| UNIDADECOMERCIAL | VARCHAR2(6) | Unidade comercial do produto | OPERACIONAL | — |
| QTUNITCX | NUMBER(8,2) | Quantidade unitária do produto referente a unidade comercial. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
