# 📊 Tabela: PCAGENDAFORNEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNEC | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODCOMPRADOR | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PERIODICIDADE | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| DIASEMANA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| DTPROXIMAVISITA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| OBS | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| HORAVISITA | NUMBER(2,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| MINUTOVISITA | NUMBER(2,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| USAPERIODICIDADE | VARCHAR2(1) | Usa agenda por periocidade. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Apresenta o código da filial do agendamento | CHAVE PRIMÁRIA (PK) | — |
| HORAVISITAFIM | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTOVISITAFIM | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
