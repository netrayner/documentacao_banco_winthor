# 📊 Tabela: PCXMLEAN

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código filial | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código produto | CHAVE PRIMÁRIA (PK) | — |
| EANXML | VARCHAR2(20) | Codigo EAN do xml | CHAVE PRIMÁRIA (PK) | — |
| FATORAUTOMATICO | VARCHAR2(1) | Fator automatico | OPERACIONAL | — |
| TIPOFATOR | VARCHAR2(1) | Tipo do Fator | OPERACIONAL | — |
| FATOR | NUMBER(22,15) | Fato de conversao | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
