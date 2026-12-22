# 📊 Tabela: PCINDIFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODINDENIZ | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,6) | Sem descrição | OPERACIONAL | — |
| PVENDA | NUMBER(12,3) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de Inclusão no registro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração no registro | OPERACIONAL | — |
| RECOLHER | VARCHAR2(1) | Informa se o produto avariado é para ser recolhido. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
