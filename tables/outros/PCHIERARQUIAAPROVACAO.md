# 📊 Tabela: PCHIERARQUIAAPROVACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODHIERARQUIA | NUMBER(10,0) | Código Chave Primária da hierarquia | CHAVE PRIMÁRIA (PK) | — |
| TIPOOPERACAO | VARCHAR2(1) | Tipo da operação(A = Adiantamento, P = Prestação de contas) | OPERACIONAL | — |
| TIPOHIERARQUIA | VARCHAR2(1) | Tipo da hierarquia(F = Filial, C = Centro de custo, P = Participante) | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| CODAPROVADOR1 | NUMBER(8,0) | Código do aprovador número 1 | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| CODSUBSTITUTO1 | NUMBER(8,0) | Código do substituto número 1 | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| DTINICIALSUB1 | DATE | Data inicial do substituto número 1 | OPERACIONAL | — |
| DTFINALSUB1 | DATE | Data final do substituto número 1 | OPERACIONAL | — |
| CODAPROVADOR2 | NUMBER(8,0) | Código do aprovador número 2 | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| CODSUBSTITUTO2 | NUMBER(8,0) | Código do substituto número 2 | CHAVE ESTRANGEIRA (FK) | [PCEMPR](../core/PCEMPR.md) |
| DTINICIALSUB2 | DATE | Data inicial do substituto número 2 | OPERACIONAL | — |
| DTFINALSUB2 | DATE | Data final do substituto número 2 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
