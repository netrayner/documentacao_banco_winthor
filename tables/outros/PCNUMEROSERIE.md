# 📊 Tabela: PCNUMEROSERIE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| NUMSERIE | VARCHAR2(60) | Número de série | CHAVE PRIMÁRIA (PK) | — |
| BLOQUEIO | VARCHAR2(1) | Bloqueio | OPERACIONAL | — |
| AVARIA | VARCHAR2(1) | Avaria | OPERACIONAL | — |
| RESERVADA | VARCHAR2(1) | Reservada | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
