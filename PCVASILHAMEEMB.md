# 📊 Tabela: PCVASILHAMEEMB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODVASILHAME | NUMBER(6,0) | Codigo Vasilhame | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(40) | Descricao do vasilhame | OPERACIONAL | — |
| PERMITEVENDA | VARCHAR2(1) | Permite venda | OPERACIONAL | — |
| PVENDA | NUMBER(12,3) | Preço de venda | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Codigo Auxiliar | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Codigo Filial | CHAVE PRIMÁRIA (PK) | — |
| DTEXCLUSAO | DATE | Sem descrição | OPERACIONAL | — |
| USUARIOEXCLUSAO | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| ENGRADADO | VARCHAR2(1) | VARCHAR2(1) | OPERACIONAL | — |
| CONTROLAESTOQUE | VARCHAR2(1) | VARCHAR2(1) | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | NUMBER(6) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
