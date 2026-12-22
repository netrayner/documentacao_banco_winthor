# 📊 Tabela: PCNUMEROSERIECONFERENCIAOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | [PCNUMEROSERIE](../outros/PCNUMEROSERIE.md) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCNUMEROSERIE](../outros/PCNUMEROSERIE.md) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCITEMSERVICO](../outros/PCITEMSERVICO.md) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCNUMEROSERIE](../outros/PCNUMEROSERIE.md) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCITEMSERVICO](../outros/PCITEMSERVICO.md) |
| NUMSERIE | VARCHAR2(60) | Número de série | CHAVE PRIMÁRIA (PK) | [PCNUMEROSERIE](../outros/PCNUMEROSERIE.md) |
| NUMOSSERVICO | NUMBER(6,0) | Número de pedido | CHAVE ESTRANGEIRA (FK) | [PCITEMSERVICO](../outros/PCITEMSERVICO.md) |
| CODEQUIPAMENTO | NUMBER(6,0) | Número do equipamento | CHAVE ESTRANGEIRA (FK) | [PCITEMSERVICO](../outros/PCITEMSERVICO.md) |
| NUMSERIEEQUIP | VARCHAR2(30) | Número do número de série do equipamento | CHAVE ESTRANGEIRA (FK) | [PCITEMSERVICO](../outros/PCITEMSERVICO.md) |
| DATASEPARACAO | DATE | Data da separação do produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
