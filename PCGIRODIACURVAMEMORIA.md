# 📊 Tabela: PCGIRODIACURVAMEMORIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(10,0) | Identificador único do produto | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| TIPOANALISE | VARCHAR2(1) | Tipo de analise da curva F ou Q | CHAVE PRIMÁRIA (PK) | — |
| QUANTIDADETOTAL | NUMBER(16,2) | Quantidade total de venda analisada | OPERACIONAL | — |
| VENDATOTAL | NUMBER(16,2) | Valor total de venda analisada | OPERACIONAL | — |
| PRECOMEDIO | NUMBER(16,2) | Preço médio no periodo da curva | OPERACIONAL | — |
| GIRODIA | NUMBER(16,2) | Valor de giro diário no periodo da curva | OPERACIONAL | — |
| PORCENTAGEM | NUMBER(16,2) | Porcentagem do produto referente ao lucro | OPERACIONAL | — |
| PARTICIPACAO | NUMBER(16,2) | Participação do produto referente a Curva ABC | OPERACIONAL | — |
| CHAVECURVA | VARCHAR2(30) | Identificador da curva que o produto pertence | OPERACIONAL | — |
| TIPOCURVA | VARCHAR2(1) | Tipo de curva (F ou Q) que o produto pertence | OPERACIONAL | — |
| CHAVESUBCURVA | VARCHAR2(30) | Identificador da sub-curva que o produto pertence | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
