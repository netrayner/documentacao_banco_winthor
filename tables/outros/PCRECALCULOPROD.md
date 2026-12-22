# 📊 Tabela: PCRECALCULOPROD

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial para recalculo | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto a ser recalculado | CHAVE PRIMÁRIA (PK) | — |
| DTRECALCULO | DATE | Data incial para recalculo do produto | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data em que o registro foi incluido na tabela | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Numtransvenda | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,6) | Quantidade de itens | OPERACIONAL | — |
| TIPOREGISTRO | VARCHAR2(1) | Tipo de registro de venda | CHAVE PRIMÁRIA (PK) | — |
| ATUALIZADO507 | VARCHAR2(1) | Indica se o registro já foi recalculado pela 507 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
