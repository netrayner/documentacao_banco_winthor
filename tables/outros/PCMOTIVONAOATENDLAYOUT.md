# 📊 Tabela: PCMOTIVONAOATENDLAYOUT

> **Descrição (Oracle):** Depara dos Motivos de Não Atendimento

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| LAYOUT | NUMBER(2,0) | Código do Layout | CHAVE PRIMÁRIA (PK) | — |
| CODMOTIVONAOATEND | NUMBER(3,0) | Código do Motivo de Não Atendimento | CHAVE PRIMÁRIA (PK) | — |
| TIPOREG | VARCHAR2(1) | Tipo de Registro (C - Cabeçalho; I - Itens; A - Ambos) | CHAVE PRIMÁRIA (PK) | — |
| CODMOTIVOLAYOUT | VARCHAR2(10) | Código do Motivo no Layout correspondente | OPERACIONAL | — |
| DESCMOTIVOLAYOUT | VARCHAR2(60) | Descrição do Motivo no Layout correspondente | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
