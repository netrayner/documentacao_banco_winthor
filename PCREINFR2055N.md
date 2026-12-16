# 📊 Tabela: PCREINFR2055N

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| R2055C_ID | NUMBER(8,0) | Identificador R2055 cabeçalho | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial referente a Nota Fiscal | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota Fiscal | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Número de Transação da Nota Fiscal | OPERACIONAL | — |
| MODELO | VARCHAR2(2) | Modelo da Nota Fiscal | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de Emissão da Nota Fiscal | OPERACIONAL | — |
| VLTOTALNOTA | NUMBER(12,2) | Valor Total da Nota Fiscal | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
