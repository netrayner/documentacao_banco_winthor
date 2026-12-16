# 📊 Tabela: PCOPILOTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTE | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| QT | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| NUMOP | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTREQUISITADO | NUMBER(20,8) | Campo que armazena o valor consumido de cada lote de cada produto caso o produto seja controlado por lote | OPERACIONAL | — |
| DTBAIXA | DATE | Sem descrição | OPERACIONAL | — |
| FRACAOUMIDA | VARCHAR2(5) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(4,0) | Indica sequencial das MPS. | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTEORI | VARCHAR2(15) | Indica o lote de origem. | OPERACIONAL | — |
| QTPERDA | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
