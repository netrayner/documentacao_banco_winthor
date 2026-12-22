# 📊 Tabela: PCRAZAOFORNECSALDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MES | NUMBER(2,0) | Indica o mês gerador do razão auxiliar. | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Indica o ano gerador do razão auxiliar. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Indica o código do fornecedor. | CHAVE PRIMÁRIA (PK) | — |
| VLSALDOINICIAL | NUMBER(18,2) | Indica o valordo saldo inicial. | OPERACIONAL | — |
| FORNECEDOR | VARCHAR2(60) | Indica o nome do fornecedor. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
