# 📊 Tabela: PCINVENTLOTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMINVENT | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT1 | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| QT2 | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| QT3 | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTESTGER | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| QTLOTE | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| DATACONT1 | DATE | Sem descrição | OPERACIONAL | — |
| DATACONT2 | DATE | Sem descrição | OPERACIONAL | — |
| DATACONT3 | DATE | Sem descrição | OPERACIONAL | — |
| DTATUALIZADO | DATE | Sem descrição | OPERACIONAL | — |
| QTATUALIZADA | NUMBER(22,2) | Indica o estoque que foi atualizado no inventário. | OPERACIONAL | — |
| DTVAL1 | DATE | Data de Validade 1 | OPERACIONAL | — |
| DTVAL2 | DATE | Data de Validade 2 | OPERACIONAL | — |
| DTVAL3 | DATE | Data de Validade 3 | OPERACIONAL | — |
| DTVALIDADE | DATE | Campo para data de validade | OPERACIONAL | — |
| QTEST | NUMBER(22,8) | Estoque Contábil do produto | OPERACIONAL | — |
| QTUTILIZAATUALIZACAO | NUMBER(22,8) | Quantidade utilizada na atualização do estoque. | OPERACIONAL | — |
| CUSTO | NUMBER(18,6) | Custo do produto no invetário | OPERACIONAL | — |
| CODLOCAL | VARCHAR2(20) | Código do local do inventário | CHAVE ESTRANGEIRA (FK) | [PCLOCALINVENTARIO](PCLOCALINVENTARIO.md) |
| GERARNFENTRADA | VARCHAR2(1) | Indica se foi gerada NF de entrada do inventário pela 1188. | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Codigo agregacao do produto. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
