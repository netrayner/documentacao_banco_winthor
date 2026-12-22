# 📊 Tabela: PCREMANEJD

> **Descrição (Oracle):** Tabela de Remessa de Remanejamento - Detalhes

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREMANEJI | NUMBER(10,0) | Código que identifica a combinação: nº pedido, cod. Filial origem, cod. Filial destino e nº remessa remanejamento. | CHAVE PRIMÁRIA (PK) | — |
| NUMREMESSA | NUMBER(10,0) | Número da remessa de remanejamento. | CHAVE ESTRANGEIRA (FK) | [PCREMANEJ](PCREMANEJ.md) |
| NUMPED | NUMBER(10,0) | Número do pedido TV=10. | OPERACIONAL | — |
| CODFILIALORIG | VARCHAR2(2) | Código filial origem. | OPERACIONAL | — |
| CODFILIALDEST | VARCHAR2(2) | Código filial destino. | OPERACIONAL | — |
| DTFINALIZAORIG | DATE | Data finalização da etapa origem. | OPERACIONAL | — |
| DTFINALIZADEST | DATE | Data finalização da etapa destino. | OPERACIONAL | — |
| MOTIVODIVERGORIG | VARCHAR2(500) | Motivo divergência origem. | OPERACIONAL | — |
| MOTIVODIVERGDEST | VARCHAR2(500) | Motivo divergência destino. | OPERACIONAL | — |
| CODFUNCFINALIZAORIG | NUMBER(6,0) | Código do funcionário responsável pela finalização da etapa origem. | OPERACIONAL | — |
| CODFUNCFINALIZADEST | NUMBER(6,0) | Código do funcionário responsável pela finalização da etapa destino. | OPERACIONAL | — |
| HORAFINALIZAORIG | NUMBER(4,0) | Hora finalização etapa na filial origem. | OPERACIONAL | — |
| HORAFINALIZADEST | NUMBER(4,0) | Hora finalização etapa na filial destino. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
