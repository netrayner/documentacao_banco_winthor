# 📊 Tabela: PCLOGPRODUTOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUR | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATAALTERACAO | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CAMPOALTERADO | VARCHAR2(20) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| VALORANTERIORDOCAMPO | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| VALORATUALDOCAMPO | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto que foi alterado. | CHAVE PRIMÁRIA (PK) | — |
| ROTINALANC | VARCHAR2(40) | Indica a rotina dos lançamento. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
