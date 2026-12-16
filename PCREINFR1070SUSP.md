# 📊 Tabela: PCREINFR1070SUSP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| R1070_ID | NUMBER(8,0) | Identificador R1070 | CHAVE ESTRANGEIRA (FK) | [PCREINFR1070](PCREINFR1070.md) |
| CODINDICATIVOSUSPENSAO | VARCHAR2(20) | Código indicativo de suspensão | OPERACIONAL | — |
| INDICATIVOSUSPEXIGIB | CHAR(2) | Indicativo suspensão exigibilidade | OPERACIONAL | — |
| DTDECISAO | DATE | Data de decisão | OPERACIONAL | — |
| INDICATIVODEPOSITOINTEG | CHAR(1) | Indicativo do depósito do montante integral | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
