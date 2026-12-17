# 📊 Tabela: PCVOLUMEOSLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODVOLUMEOSLOG | NUMBER(10,0) | Código chave primária | CHAVE PRIMÁRIA (PK) | — |
| NUMOS | NUMBER(10,0) | Número da ordem de serviço | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMVOL | NUMBER(4,0) | Número do volume | CHAVE PRIMÁRIA (PK) | — |
| CODFUNC | NUMBER(8,0) | Código do funcionário | OPERACIONAL | — |
| DATCAD | DATE | Data da Gravação. | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do Lote | OPERACIONAL | — |
| CODENDERECO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
