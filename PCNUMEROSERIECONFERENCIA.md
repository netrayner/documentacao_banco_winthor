# 📊 Tabela: PCNUMEROSERIECONFERENCIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | [PCNUMEROSERIE](PCNUMEROSERIE.md) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCNUMEROSERIE](PCNUMEROSERIE.md) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCNUMEROSERIE](PCNUMEROSERIE.md) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCPEDI](PCPEDI.md) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCPEDI](PCPEDI.md) |
| NUMSERIE | VARCHAR2(60) | Número de série | CHAVE PRIMÁRIA (PK) | [PCNUMEROSERIE](PCNUMEROSERIE.md) |
| NUMPED | NUMBER(10,0) | Número de pedido | CHAVE ESTRANGEIRA (FK) | [PCPEDI](PCPEDI.md) |
| NUMSEQ | NUMBER(20,0) | Número da sequência do item | CHAVE ESTRANGEIRA (FK) | [PCPEDI](PCPEDI.md) |
| DATASEPARACAO | DATE | Data da separação do produto | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
